"""Settings, loaded from environment variables (.env supported). The API key is never logged."""
from __future__ import annotations

import os
from dataclasses import dataclass, field

try:  # optional dependency
    from dotenv import load_dotenv

    load_dotenv()
except Exception:  # pragma: no cover
    pass


def _f(name: str, default: float) -> float:
    raw = os.getenv(name)
    return float(raw) if raw not in (None, "") else default


def _i(name: str, default: int) -> int:
    raw = os.getenv(name)
    return int(raw) if raw not in (None, "") else default


@dataclass
class RiskSettings:
    """Thresholds behind every verdict. All are shown in the report next to the numbers they judge."""

    max_exit_slippage: float = 0.02      # 2% estimated price impact to sell the whole position
    trapped_slippage: float = 0.15       # >15% impact = effectively trapped
    participation: float = 0.10          # assume you can be at most 10% of 24h volume
    max_days_to_exit: float = 1.0        # want to be out within one day at that participation
    risk_pct: float = 0.02               # 1-day 95% VaR budget per position, as share of bankroll
    fee_bps: float = 30.0                # assumed DEX fee per swap (pool fees are not in the API response)
    min_pool_reserve_usd: float = 1_000  # pools shallower than this are ignored for exits
    min_total_reserve_usd: float = 10_000 # below this the token is flagged as thin
    single_pool_share: float = 0.85      # >85% of liquidity in one pool = concentration flag
    max_price_dispersion: float = 0.03   # >3% price gap between pools = flag
    max_daily_vol: float = 0.15          # >15% daily volatility = flag
    z_95: float = 1.645                  # one-sided 95% normal quantile
    extra_trusted_quotes: tuple = ()     # more counterparty mints to trust (env TRUSTED_QUOTES, comma-separated)

    @classmethod
    def from_env(cls) -> "RiskSettings":
        d = cls()
        return cls(
            max_exit_slippage=_f("MAX_EXIT_SLIPPAGE", d.max_exit_slippage),
            trapped_slippage=_f("TRAPPED_SLIPPAGE", d.trapped_slippage),
            participation=_f("PARTICIPATION", d.participation),
            max_days_to_exit=_f("MAX_DAYS_TO_EXIT", d.max_days_to_exit),
            risk_pct=_f("RISK_PCT", d.risk_pct),
            fee_bps=_f("FEE_BPS", d.fee_bps),
            min_pool_reserve_usd=_f("MIN_POOL_RESERVE_USD", d.min_pool_reserve_usd),
            min_total_reserve_usd=_f("MIN_TOTAL_RESERVE_USD", d.min_total_reserve_usd),
            single_pool_share=_f("SINGLE_POOL_SHARE", d.single_pool_share),
            max_price_dispersion=_f("MAX_PRICE_DISPERSION", d.max_price_dispersion),
            max_daily_vol=_f("MAX_DAILY_VOL", d.max_daily_vol),
            extra_trusted_quotes=tuple(x.strip() for x in os.getenv("TRUSTED_QUOTES", "").split(",") if x.strip()),
        )


@dataclass
class AppSettings:
    coingecko_api_key: str = field(default="", repr=False)
    coingecko_plan: str = "demo"  # "demo" (free key) or "pro" (paid / hackathon Analyst key)
    coingecko_rpm: int = 30
    solana_rpc_url: str = "https://api.mainnet-beta.solana.com"
    min_value_usd: float = 5.0
    max_tokens: int = 15
    ohlcv_hours: int = 168
    reports_dir: str = "reports"
    risk: RiskSettings = field(default_factory=RiskSettings)

    @classmethod
    def from_env(cls) -> "AppSettings":
        plan = os.getenv("COINGECKO_PLAN", "demo").strip().lower()
        return cls(
            coingecko_api_key=os.getenv("COINGECKO_API_KEY", "").strip(),
            coingecko_plan=plan if plan in ("demo", "pro") else "demo",
            coingecko_rpm=_i("COINGECKO_RPM", 30 if plan != "pro" else 250),
            solana_rpc_url=os.getenv("SOLANA_RPC_URL", cls.solana_rpc_url).strip(),
            min_value_usd=_f("MIN_VALUE_USD", 5.0),
            max_tokens=_i("MAX_TOKENS", 15),
            ohlcv_hours=_i("OHLCV_HOURS", 168),
            reports_dir=os.getenv("REPORTS_DIR", "reports"),
            risk=RiskSettings.from_env(),
        )
