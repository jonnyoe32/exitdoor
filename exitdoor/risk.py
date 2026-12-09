"""Pure risk math. No I/O, fully unit-tested.

Model notes (shown to users in the report):
* Price impact uses the constant-product (x*y=k) formula on the token's side of each pool,
  taking that side as half of the pool's USD reserve. Concentrated-liquidity pools (Orca
  Whirlpools, Raydium CLMM, Meteora DLMM) can be deeper or shallower near the current price,
  so this is an estimate, not a quote.
* Splitting a sell across several pools is modelled as one pool with their combined depth,
  which is what an ideal router would approach.
* Volatility is the sample standard deviation of hourly log returns, scaled by sqrt(24).
* VaR is parametric (normal) 1-day 95%: 1.645 * daily vol * position value, capped at value.
"""
from __future__ import annotations

import math
from statistics import median, stdev
from typing import Iterable, Sequence


def sell_impact(trade_usd: float, token_side_usd: float) -> float:
    """Average-price shortfall vs mid when selling `trade_usd` of a token into a CPMM pool
    whose token side holds `token_side_usd`. Returns a fraction in [0, 1)."""
    if trade_usd <= 0:
        return 0.0
    if token_side_usd <= 0:
        return 1.0
    return trade_usd / (token_side_usd + trade_usd)


def buy_impact(trade_usd: float, quote_side_usd: float) -> float:
    """Average-price premium vs mid when buying with `trade_usd` from a CPMM pool whose
    quote side holds `quote_side_usd`. Can exceed 1 for very large trades."""
    if trade_usd <= 0:
        return 0.0
    if quote_side_usd <= 0:
        return math.inf
    return trade_usd / quote_side_usd


def max_sell_for_impact(max_impact: float, token_side_usd: float) -> float:
    """Largest sell (USD) whose CPMM average shortfall stays <= max_impact. Inverse of sell_impact."""
    if token_side_usd <= 0 or max_impact <= 0:
        return 0.0
    if max_impact >= 1:
        return math.inf
    return max_impact * token_side_usd / (1.0 - max_impact)


def log_returns(closes: Sequence[float]) -> list[float]:
    """Log returns of a chronologically ordered (oldest first) close series; non-positive closes skipped."""
    clean = [c for c in closes if c and c > 0]
    return [math.log(b / a) for a, b in zip(clean, clean[1:])]


def daily_vol_from_hourly(closes: Sequence[float], hours_per_candle: float = 1.0) -> float | None:
    rets = log_returns(closes)
    if len(rets) < 12:
        return None
    return stdev(rets) * math.sqrt(24.0 / hours_per_candle)


def max_drawdown(closes: Sequence[float]) -> float | None:
    clean = [c for c in closes if c and c > 0]
    if len(clean) < 2:
        return None
    peak, mdd = clean[0], 0.0
    for c in clean:
        peak = max(peak, c)
        mdd = max(mdd, 1.0 - c / peak)
    return mdd


def var_95_1d(value_usd: float, daily_vol: float | None, z: float = 1.645) -> float | None:
    if daily_vol is None:
        return None
    return min(value_usd, z * daily_vol * value_usd)


def days_to_exit(value_usd: float, volume_24h_usd: float, participation: float) -> float:
    if value_usd <= 0:
        return 0.0
    cap = volume_24h_usd * participation
    return math.inf if cap <= 0 else value_usd / cap


def dispersion(prices: Iterable[float]) -> float | None:
    """(max - min) / median across pool prices for the same token."""
    p = [x for x in prices if x and x > 0]
    if len(p) < 2:
        return None
    return (max(p) - min(p)) / median(p)


def size_caps(
    token_side_usd: float,
    volume_24h_usd: float,
    daily_vol: float | None,
    bankroll_usd: float,
    max_impact: float,
    participation: float,
    max_days: float,
    risk_pct: float,
    z: float = 1.645,
) -> dict[str, float]:
    """The three independent caps on position size, in USD. The recommendation is the smallest."""
    caps = {
        "liquidity": max_sell_for_impact(max_impact, token_side_usd),
        "volume": volume_24h_usd * participation * max_days,
    }
    if daily_vol and daily_vol > 0 and bankroll_usd > 0:
        caps["volatility"] = bankroll_usd * risk_pct / (z * daily_vol)
    return caps


def binding(caps: dict[str, float]) -> tuple[str, float]:
    name = min(caps, key=lambda k: caps[k])
    return name, caps[name]
