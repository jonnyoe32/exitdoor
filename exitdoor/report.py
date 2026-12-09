"""Render a report as Markdown / console text and persist it (JSON + Markdown + decisions.jsonl)."""
from __future__ import annotations

import json
import os
import re


def _usd(v) -> str:
    return "n/a" if v is None else f"${v:,.2f}"


def _pct(v, d=2) -> str:
    return "n/a" if v is None else f"{v * 100:.{d}f}%"


def _days(v) -> str:
    return "never (no volume)" if v is None else (f"{v * 24:.1f} h" if v < 1 else f"{v:.1f} d")


def to_markdown(rep: dict) -> str:
    s, ctx = rep["summary"], rep["context"]
    L = [f"# ExitDoor report ({rep['mode']})", ""]
    if rep["mode"] == "wallet":
        L.append(f"Wallet `{ctx['owner']}` at Solana slot {ctx['slot']}. Bankroll for sizing: {_usd(ctx['bankroll_usd'])}.")
    else:
        L.append(f"Plan: put {_usd(ctx['size_usd'])} into `{ctx['mint']}`. "
                 + (f"Bankroll {_usd(ctx['bankroll_usd'])}." if ctx.get('bankroll_usd') else "No bankroll given, so the volatility (VaR) size cap is off; pass --bankroll to enable it."))
    L += [
        f"Generated {rep['generated_local']} ({rep['generated_utc']}).",
        "",
        f"**{s['positions_analysed']} positions, {_usd(s['value_analysed_usd'])} analysed. "
        f"Estimated cost to exit everything now: {_usd(s['exit_cost_usd'])}. "
        f"{_pct(s['share_not_ok'], 1)} of value is CAUTION or TRAPPED.** "
        f"Verdicts: {s['verdicts']}. Unpriced tokens: {s['unpriced_tokens']}.",
        "",
        "| Token | Value | Verdict | Exit impact | Exit cost | Time to exit | Daily vol | 1-day VaR95 | Max size (binding cap) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rep["results"]:
        m, z = r["metrics"], r["sizing"]
        L.append(
            f"| {r['symbol']} | {_usd(r['value_usd'])} | **{r['verdict']}** | {_pct(m['exit_impact_all_pools'])} | "
            f"{_usd(m['exit_cost_usd'])} | {_days(m['days_to_exit'])} | {_pct(m['daily_vol'], 1)} | "
            f"{_usd(m['var95_1d_usd'])} | {_usd(z['recommended_max_usd'])} ({z['binding_cap']}) |"
        )
    for r in rep["results"]:
        m = r["metrics"]
        L += ["", f"## {r['symbol']} `{r['mint']}`: {r['verdict']}"]
        if m.get("round_trip_cost_usd") is not None:
            L.append(f"- Round trip (buy now, sell now) est. cost: {_usd(m['round_trip_cost_usd'])} "
                     f"(entry impact {_pct(m['entry_impact_all_pools'])}, exit impact {_pct(m['exit_impact_all_pools'])}, fees x2).")
        d = m["deepest_pool"]
        if d:
            L.append(f"- Deepest pool: {d['name']} on {d['dex']} (`{d['address']}`), liquidity {_usd(d['reserve_usd'])}, "
                     f"{_pct(m['deepest_pool_share'], 1)} of usable liquidity. Selling only there: {_pct(m['exit_impact_deepest_pool'])} impact.")
        L.append(f"- Usable pools {m['usable_pools']}/{m['pools_seen']}, total liquidity {_usd(m['total_reserve_usd'])}, "
                 f"24h volume {_usd(m['volume_24h_usd'])}, price dispersion {_pct(m['price_dispersion'])}, "
                 f"max drawdown over {m['candles']} hourly candles {_pct(m['max_drawdown_window'], 1)}.")
        if m.get("untrusted_pools"):
            L.append(f"- Ignored {m['untrusted_pools']} pools paired with tokens outside the trusted list "
                     f"(claimed liquidity {_usd(m['untrusted_claimed_reserve_usd'])}); that liquidity can be faked by pricing a junk token high.")
        caps = ", ".join(f"{k} {_usd(v)}" for k, v in r["sizing"]["caps_usd"].items())
        L.append(f"- Size caps: {caps}. Trim suggested: {_usd(r['sizing']['trim_usd'])}.")
        L.append("- Decision log:")
        for e in r["decision_log"]:
            L.append(f"  - {'PASS' if e['passed'] else e['level']} {e['rule']} {e['check']}: {e['value']} vs {e['threshold']}  ← `{e['source']}`")
    if rep["unpriced"]:
        L += ["", "## Unpriced tokens (no CoinGecko onchain price)"]
        L += [f"- `{u['mint']}` amount {u['amount']}: {u['why']}" for u in rep["unpriced"]]
    L += [
        "",
        "## Assumptions",
        "- Exit depth only counts pools paired with SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL or JUP (extend with TRUSTED_QUOTES).",
        "- Price impact: constant-product (x·y=k) on the token side of each pool (half its USD liquidity); "
        "concentrated-liquidity pools may differ. Sells split across pools as one combined pool (ideal router).",
        f"- Fee per swap assumed {rep['settings']['fee_bps']} bps. VaR = {rep['settings']['z_95']} × daily vol × value (normal, 1-day, 95%).",
        f"- Thresholds: {json.dumps(rep['settings'])}",
        f"- {len(rep['api_calls'])} CoinGecko API calls, RPC calls: {', '.join(rep['rpc_calls']) or 'none'}.",
        "",
        f"_{rep['attribution']}_  ",
        f"_{rep['disclaimer']}_",
    ]
    return "\n".join(L)


def save(rep: dict, reports_dir: str = "reports") -> tuple[str, str]:
    os.makedirs(reports_dir, exist_ok=True)
    tag = rep["context"].get("owner") or rep["context"].get("mint") or "report"
    stem = os.path.join(reports_dir, f"{rep['generated_utc'].replace(':', '')}_{rep['mode']}_{re.sub(r'[^A-Za-z0-9]', '', tag)[:10]}")
    with open(stem + ".json", "w") as f:
        json.dump(rep, f, indent=2, default=str)
    with open(stem + ".md", "w") as f:
        f.write(to_markdown(rep))
    with open(os.path.join(reports_dir, "decisions.jsonl"), "a") as f:
        for r in rep["results"]:
            f.write(json.dumps({"at_utc": rep["generated_utc"], "mode": rep["mode"], "mint": r["mint"], "symbol": r["symbol"],
                                "value_usd": r["value_usd"], "verdict": r["verdict"], "binding_cap": r["sizing"]["binding_cap"],
                                "recommended_max_usd": r["sizing"]["recommended_max_usd"], "rules": r["decision_log"]}, default=str) + "\n")
    return stem + ".json", stem + ".md"
