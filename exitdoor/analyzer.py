"""Fetch -> parse -> assess. `assess()` is pure so every rule is unit-testable."""
from __future__ import annotations

import math
from datetime import datetime, timezone
from typing import Any, Callable

from . import risk
from .cg_client import NETWORK, CoinGecko
from .config import AppSettings, RiskSettings
from .solana_rpc import WSOL_MINT, Holding, SolanaRPC, is_pubkey

LEVELS = {"OK": 0, "CAUTION": 1, "TRAPPED": 2}
EP_PRICE = f"/onchain/simple/networks/{NETWORK}/token_price/{{mint}}"
EP_POOLS = f"/onchain/networks/{NETWORK}/tokens/{{mint}}/pools"
EP_OHLCV = f"/onchain/networks/{NETWORK}/pools/{{pool}}/ohlcv/hour"

# Counterparties whose USD value we trust. Liquidity paired against anything else can be faked by
# pricing a junk token high (we saw a "MONERO / SOL" pool claiming ~$1.9B), so it is reported but not
# counted as exit depth. Extend with TRUSTED_QUOTES in .env.
TRUSTED_QUOTES = {
    "So11111111111111111111111111111111111111112": "SOL",
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": "USDC",
    "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB": "USDT",
    "2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo": "PYUSD",
    "J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn": "JitoSOL",
    "mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So": "mSOL",
    "jupSoLaHXQiZZTSfEWMTRRgpnyFm8f6sZdosWBjx93v": "JupSOL",
    "bSo13r4TkiE4KumL71LsHTPpL2euBYLFx6h9HP3piy1": "bSOL",
    "JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN": "JUP",
}


def _num(v: Any) -> float | None:
    try:
        f = float(v)
        return f if math.isfinite(f) else None
    except (TypeError, ValueError):
        return None


def _addr(jsonapi_id: str) -> str:
    """'solana_<address>' -> '<address>'."""
    return jsonapi_id.split("_", 1)[1] if "_" in jsonapi_id else jsonapi_id


# ---------------------------------------------------------------- parsing
def parse_pools(resp: dict | None, mint: str) -> tuple[list[dict], dict]:
    """Return (pools that contain `mint`, token meta {symbol, name})."""
    if not resp:
        return [], {}
    included = {i.get("id"): i.get("attributes", {}) for i in resp.get("included", []) or []}
    pools, meta = [], {}
    for p in resp.get("data", []) or []:
        a = p.get("attributes", {}) or {}
        rel = p.get("relationships", {}) or {}
        base_id = ((rel.get("base_token") or {}).get("data") or {}).get("id", "")
        quote_id = ((rel.get("quote_token") or {}).get("data") or {}).get("id", "")
        dex_id = ((rel.get("dex") or {}).get("data") or {}).get("id", "")
        if _addr(base_id) == mint:
            side, mine_id, other_id, price = "base", base_id, quote_id, a.get("base_token_price_usd")
        elif _addr(quote_id) == mint:
            side, mine_id, other_id, price = "quote", quote_id, base_id, a.get("quote_token_price_usd")
        else:
            continue
        if not meta and mine_id in included:
            meta = {"symbol": included[mine_id].get("symbol"), "name": included[mine_id].get("name")}
        pools.append(
            {
                "address": a.get("address") or _addr(p.get("id", "")),
                "name": a.get("name"),
                "dex": dex_id,
                "side": side,
                "pair_symbol": (included.get(other_id) or {}).get("symbol"),
                "pair_mint": _addr(other_id),
                "price_usd": _num(price),
                "reserve_usd": _num(a.get("reserve_in_usd")) or 0.0,
                "volume_24h_usd": _num((a.get("volume_usd") or {}).get("h24")) or 0.0,
                "created_at": a.get("pool_created_at"),
            }
        )
    return pools, meta


def parse_ohlcv(resp: dict | None) -> list[list[float]]:
    """Return candles [ts, o, h, l, c, v] oldest first."""
    rows = (((resp or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
    clean = [[float(x) for x in r[:6]] for r in rows if len(r) >= 6]
    return sorted(clean, key=lambda r: r[0])


# ---------------------------------------------------------------- assessment
def _rule(log: list, rid: str, desc: str, value, threshold, ok: bool, level_if_fail: str, source: str):
    log.append(
        {
            "rule": rid,
            "check": desc,
            "value": value,
            "threshold": threshold,
            "passed": bool(ok),
            "level": "OK" if ok else level_if_fail,
            "source": source,
        }
    )


def assess(
    mint: str,
    symbol: str | None,
    amount: float | None,
    value_usd: float,
    price: dict,
    pools: list[dict],
    candles: list[list[float]],
    bankroll_usd: float,
    rs: RiskSettings,
) -> dict:
    trusted = set(TRUSTED_QUOTES) | set(rs.extra_trusted_quotes)

    def is_trusted(p: dict) -> bool:
        # Exit depth is only trustworthy if the OTHER side of the pool is an asset we trust.
        return p.get("pair_mint") != mint and p.get("pair_mint") in trusted

    untrusted = [p for p in pools if not is_trusted(p)]
    usable = [p for p in pools if is_trusted(p) and p["reserve_usd"] >= rs.min_pool_reserve_usd]
    total_reserve = sum(p["reserve_usd"] for p in usable)
    token_side = total_reserve / 2.0  # CPMM: the token side is half the pool
    deepest = max(usable, key=lambda p: p["reserve_usd"]) if usable else None
    deep_side = deepest["reserve_usd"] / 2.0 if deepest else 0.0
    vol24 = sum(p["volume_24h_usd"] for p in usable) or (price.get("vol_24h_usd") or 0.0)
    fee = rs.fee_bps / 10_000.0

    impact_all = risk.sell_impact(value_usd, token_side)
    impact_deep = risk.sell_impact(value_usd, deep_side)
    closes = [c[4] for c in candles]
    dvol = risk.daily_vol_from_hourly(closes)
    mdd = risk.max_drawdown(closes)
    var = risk.var_95_1d(value_usd, dvol, rs.z_95)
    dte = risk.days_to_exit(value_usd, vol24, rs.participation)
    top_share = (deepest["reserve_usd"] / total_reserve) if total_reserve else None
    disp = risk.dispersion(p["price_usd"] for p in usable)
    caps = risk.size_caps(
        token_side, vol24, dvol, bankroll_usd, rs.max_exit_slippage, rs.participation,
        rs.max_days_to_exit, rs.risk_pct, rs.z_95,
    )
    bind_name, bind_val = risk.binding(caps)
    exit_cost = value_usd * (impact_all + fee) if usable else value_usd

    src_pools = EP_POOLS.format(mint=mint)
    src_ohlcv = EP_OHLCV.format(pool=deepest["address"]) if deepest else "n/a"
    log: list[dict] = []
    _rule(log, "R1", f"pools vs SOL/USDC/USDT/LST/JUP with >= ${rs.min_pool_reserve_usd:,.0f} liquidity", len(usable), ">= 1",
          len(usable) >= 1, "TRAPPED", src_pools)
    if usable:
        _rule(log, "R2", "total usable liquidity (USD)", round(total_reserve, 2), rs.min_total_reserve_usd,
              total_reserve >= rs.min_total_reserve_usd, "CAUTION", src_pools)
        _rule(log, "R3", "est. price impact to sell whole position across pools", round(impact_all, 5),
              rs.trapped_slippage, impact_all <= rs.trapped_slippage, "TRAPPED", src_pools)
        _rule(log, "R4", "est. price impact within comfort limit", round(impact_all, 5), rs.max_exit_slippage,
              impact_all <= rs.max_exit_slippage, "CAUTION", src_pools)
        _rule(log, "R5", f"days to exit at {rs.participation:.0%} of 24h volume",
              None if math.isinf(dte) else round(dte, 3), rs.max_days_to_exit, dte <= rs.max_days_to_exit,
              "TRAPPED" if math.isinf(dte) else "CAUTION", src_pools)  # zero 24h volume = nobody to sell to
        _rule(log, "R6", "daily volatility (hourly log returns x sqrt 24)",
              None if dvol is None else round(dvol, 5), rs.max_daily_vol,
              dvol is not None and dvol <= rs.max_daily_vol, "CAUTION", src_ohlcv)
        _rule(log, "R7", "share of liquidity in the single deepest pool",
              None if top_share is None else round(top_share, 4), rs.single_pool_share,
              top_share is not None and top_share <= rs.single_pool_share, "CAUTION", src_pools)
        _rule(log, "R8", "price dispersion across pools", None if disp is None else round(disp, 5),
              rs.max_price_dispersion, disp is None or disp <= rs.max_price_dispersion, "CAUTION", src_pools)
        _rule(log, "R9", f"position <= recommended max size (binding cap: {bind_name})", round(value_usd, 2),
              round(bind_val, 2), value_usd <= bind_val, "CAUTION", f"{src_pools} + {src_ohlcv}")
    verdict = max((r["level"] for r in log), key=lambda lv: LEVELS[lv])
    reasons = [f'{r["rule"]}: {r["check"]} = {r["value"]} (limit {r["threshold"]})' for r in log if not r["passed"]]

    return {
        "mint": mint,
        "symbol": symbol or mint[:4] + "…",
        "amount": amount,
        "price_usd": price.get("price_usd") if price.get("price_usd") is not None else (deepest or {}).get("price_usd"),
        "value_usd": value_usd,
        "change_24h_pct": price.get("change_24h_pct"),
        "verdict": verdict,
        "reasons": reasons,
        "metrics": {
            "usable_pools": len(usable),
            "pools_seen": len(pools),
            "untrusted_pools": len(untrusted),
            "untrusted_claimed_reserve_usd": sum(p["reserve_usd"] for p in untrusted),
            "total_reserve_usd": total_reserve,
            "volume_24h_usd": vol24,
            "deepest_pool": deepest,
            "deepest_pool_share": top_share,
            "exit_impact_all_pools": impact_all,
            "exit_impact_deepest_pool": impact_deep,
            "assumed_fee": fee,
            "exit_cost_usd": exit_cost,
            "days_to_exit": None if math.isinf(dte) else dte,
            "daily_vol": dvol,
            "max_drawdown_window": mdd,
            "var95_1d_usd": var,
            "price_dispersion": disp,
            "candles": len(candles),
        },
        "sizing": {
            "caps_usd": {k: (None if math.isinf(v) else v) for k, v in caps.items()},
            "binding_cap": bind_name,
            "recommended_max_usd": None if math.isinf(bind_val) else bind_val,
            "trim_usd": max(0.0, value_usd - bind_val) if not math.isinf(bind_val) else 0.0,
        },
        "pools": sorted(pools, key=lambda p: -p["reserve_usd"])[:8],
        "decision_log": log,
        "sources": {"price": EP_PRICE.format(mint=mint), "pools": src_pools, "ohlcv": src_ohlcv},
    }


# ---------------------------------------------------------------- orchestration
class Analyzer:
    def __init__(self, settings: AppSettings, cg: CoinGecko | None = None, rpc: SolanaRPC | None = None,
                 progress: Callable[[str], None] | None = None):
        self.s = settings
        self.cg = cg or CoinGecko(settings.coingecko_api_key, settings.coingecko_plan, settings.coingecko_rpm)
        self.rpc = rpc or SolanaRPC(settings.solana_rpc_url)
        self.progress = progress or (lambda m: None)

    def _pools_for(self, mint: str, price: dict) -> tuple[list[dict], dict]:
        """Top pools for `mint`, merged from two rankings: the default (liquidity + volume) and 24h volume.
        Junk-paired pools with inflated reserve_in_usd crowd the default top 20 for big tokens (e.g. only
        1 of USDC's default top 20 pools was paired with a trusted asset), so the volume ranking is added
        when the default list doesn't capture most of the token's liquidity."""
        pools, meta = parse_pools(self.cg.top_pools(mint), mint)
        trusted = set(TRUSTED_QUOTES) | set(self.s.risk.extra_trusted_quotes)
        usable_reserve = sum(p["reserve_usd"] for p in pools
                             if p.get("pair_mint") in trusted and p["reserve_usd"] >= self.s.risk.min_pool_reserve_usd)
        token_reserve = price.get("total_reserve_usd")
        coverage_low = token_reserve is not None and usable_reserve < 0.5 * token_reserve
        if len(pools) >= 20 or coverage_low:
            more, meta2 = parse_pools(self.cg.top_pools(mint, sort="h24_volume_usd_desc"), mint)
            seen = {p["address"] for p in pools}
            pools = pools + [p for p in more if p["address"] not in seen]
            meta = meta or meta2
        return pools, meta

    def _one(self, mint: str, amount: float | None, value: float, price: dict, bankroll: float) -> dict:
        pools, meta = self._pools_for(mint, price)
        trusted = set(TRUSTED_QUOTES) | set(self.s.risk.extra_trusted_quotes)
        usable = [p for p in pools if p.get("pair_mint") in trusted and p["reserve_usd"] >= self.s.risk.min_pool_reserve_usd]
        candles: list[list[float]] = []
        if usable:
            deepest = max(usable, key=lambda p: p["reserve_usd"])
            candles = parse_ohlcv(self.cg.pool_ohlcv(deepest["address"], mint, self.s.ohlcv_hours))
        sym = meta.get("symbol") or ("SOL" if mint == WSOL_MINT else None)
        return assess(mint, sym, amount, value, price, pools, candles, bankroll, self.s.risk)

    def token(self, mint: str, size_usd: float, bankroll_usd: float | None = None) -> dict:
        """Plan mode: 'if I put $size_usd into this token, can I get out?'"""
        if not is_pubkey(mint):
            raise ValueError(f"Not a valid Solana mint address: {mint!r}")
        price = self.cg.token_prices([mint]).get(mint, {})
        res = self._one(mint, None, size_usd, price, bankroll_usd or 0.0)  # no bankroll -> no volatility cap
        entry = risk.buy_impact(size_usd, res["metrics"]["total_reserve_usd"] / 2.0)
        res["metrics"]["entry_impact_all_pools"] = None if math.isinf(entry) else entry
        res["metrics"]["round_trip_cost_usd"] = (
            None if math.isinf(entry) else size_usd * (entry + res["metrics"]["exit_impact_all_pools"] + 2 * self.s.risk.fee_bps / 1e4)
        )
        return self._wrap("token", {"mint": mint, "size_usd": size_usd, "bankroll_usd": bankroll_usd}, [res], [], None)

    def wallet(self, owner: str, bankroll_usd: float | None = None) -> dict:
        self.progress("reading holdings from Solana RPC…")
        holdings, slot = self.rpc.holdings(owner)
        self.progress(f"{len(holdings)} non-zero holdings at slot {slot}; pricing via CoinGecko…")
        prices = self.cg.token_prices([h.mint for h in holdings]) if holdings else {}
        priced, unpriced = [], []
        for h in holdings:
            p = prices.get(h.mint, {}).get("price_usd")
            (priced if p else unpriced).append((h, (p or 0.0) * h.amount))
        priced.sort(key=lambda t: -t[1])
        total = sum(v for _, v in priced)
        bankroll = bankroll_usd or total
        todo = [(h, v) for h, v in priced if v >= self.s.min_value_usd][: self.s.max_tokens]
        skipped = [
            {"mint": h.mint, "amount": h.amount, "value_usd": v, "why": "below MIN_VALUE_USD or beyond MAX_TOKENS"}
            for h, v in priced if (h, v) not in todo
        ]
        results = []
        for i, (h, v) in enumerate(todo, 1):
            self.progress(f"[{i}/{len(todo)}] {h.mint[:6]}… ${v:,.2f}")
            results.append(self._one(h.mint, h.amount, v, prices.get(h.mint, {}), bankroll))
        unpriced_list = [
            {"mint": h.mint, "amount": h.amount, "program": h.program,
             "why": "no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown"}
            for h, _ in unpriced
        ]
        return self._wrap("wallet", {"owner": owner, "slot": slot, "bankroll_usd": bankroll}, results, skipped, unpriced_list)

    def _wrap(self, mode: str, ctx: dict, results: list[dict], skipped: list, unpriced: list | None) -> dict:
        total = sum(r["value_usd"] for r in results)
        at_risk = sum(r["value_usd"] for r in results if r["verdict"] != "OK")
        now = datetime.now(timezone.utc)
        return {
            "tool": "ExitDoor",
            "mode": mode,
            "generated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generated_local": now.astimezone().strftime("%Y-%m-%d %H:%M %Z"),
            "context": ctx,
            "summary": {
                "positions_analysed": len(results),
                "value_analysed_usd": total,
                "exit_cost_usd": sum(r["metrics"]["exit_cost_usd"] for r in results),
                "value_not_ok_usd": at_risk,
                "share_not_ok": (at_risk / total) if total else 0.0,
                "var95_1d_sum_usd": sum(r["metrics"]["var95_1d_usd"] or 0 for r in results),
                "verdicts": {lv: sum(1 for r in results if r["verdict"] == lv) for lv in LEVELS},
                "unpriced_tokens": len(unpriced or []),
            },
            "settings": vars(self.s.risk),
            "results": results,
            "skipped": skipped,
            "unpriced": unpriced or [],
            "api_calls": [vars(c) for c in self.cg.calls],
            "rpc_calls": list(self.rpc.calls),
            "attribution": "Data provided by CoinGecko API (onchain data via GeckoTerminal). Holdings read from Solana mainnet RPC.",
            "disclaimer": "Estimates from a constant-product model and public market data. Not financial advice; not a quote.",
        }
