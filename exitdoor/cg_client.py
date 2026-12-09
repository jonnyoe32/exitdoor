"""Thin CoinGecko API client for the Solana onchain endpoints ExitDoor needs.

* Demo key  -> https://api.coingecko.com/api/v3      header x-cg-demo-api-key
* Pro key   -> https://pro-api.coingecko.com/api/v3  header x-cg-pro-api-key
  (the Long Tail hackathon's complimentary Analyst key is a Pro key)

Every call is recorded (path, params, HTTP status, UTC time) so each number in a report can be
traced to the request that produced it. The key itself is never stored in that log.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

import httpx

NETWORK = "solana"
DEMO_BASE = "https://api.coingecko.com/api/v3"
PRO_BASE = "https://pro-api.coingecko.com/api/v3"


class CoinGeckoError(RuntimeError):
    pass


@dataclass
class CallRecord:
    path: str
    params: dict[str, Any]
    status: int
    at_utc: str
    cached: bool = False


@dataclass
class CoinGecko:
    api_key: str = field(repr=False)
    plan: str = "demo"
    rpm: int = 30
    timeout: float = 20.0
    cache_ttl: float = 60.0
    transport: httpx.BaseTransport | None = None
    calls: list[CallRecord] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.api_key:
            raise CoinGeckoError(
                "COINGECKO_API_KEY is not set. Copy .env.example to .env and add your key "
                "(free Demo key from coingecko.com/en/api, or the hackathon Analyst key with COINGECKO_PLAN=pro)."
            )
        pro = self.plan == "pro"
        self.base = PRO_BASE if pro else DEMO_BASE
        header = "x-cg-pro-api-key" if pro else "x-cg-demo-api-key"
        self._http = httpx.Client(
            base_url=self.base,
            headers={header: self.api_key, "accept": "application/json", "user-agent": "exitdoor/0.1"},
            timeout=self.timeout,
            transport=self.transport,
        )
        self._cache: dict[tuple, tuple[float, Any]] = {}
        self._lock = threading.Lock()
        self._min_interval = 60.0 / max(self.rpm, 1)
        self._last = 0.0

    # ---------- plumbing ----------
    def _throttle(self) -> None:
        with self._lock:
            wait = self._min_interval - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        params = {k: v for k, v in (params or {}).items() if v is not None}
        key = (path, tuple(sorted(params.items())))
        hit = self._cache.get(key)
        now = time.time()
        if hit and now - hit[0] < self.cache_ttl:
            self.calls.append(CallRecord(path, params, 200, _utc(), cached=True))
            return hit[1]
        r = None
        for attempt in range(4):
            self._throttle()
            try:
                r = self._http.get(path, params=params)
            except httpx.TransportError as e:
                if attempt == 3:
                    raise CoinGeckoError(f"CoinGecko {path}: network error {type(e).__name__}") from e
                time.sleep(2 ** attempt * 2)
                continue
            self.calls.append(CallRecord(path, params, r.status_code, _utc()))
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(_retry_after(r) or min(2 ** attempt * 2, 20))
                continue
            break
        if r is None:
            raise CoinGeckoError(f"CoinGecko {path}: no response")
        if r.status_code == 404:
            return None
        if r.status_code != 200:
            # Body is safe to show (CoinGecko error JSON), the key is in a header and never echoed.
            raise CoinGeckoError(f"CoinGecko {path} -> HTTP {r.status_code}: {r.text[:300]}")
        data = r.json()
        self._cache[key] = (now, data)
        return data

    # ---------- endpoints ----------
    def token_prices(self, mints: list[str], chunk: int = 30) -> dict[str, dict[str, float | None]]:
        """GET /onchain/simple/networks/solana/token_price/{addresses}
        Returns {mint: {price_usd, vol_24h_usd, change_24h_pct, total_reserve_usd}}."""
        out: dict[str, dict[str, float | None]] = {}
        for i in range(0, len(mints), chunk):
            batch = mints[i : i + chunk]
            data = self.get(
                f"/onchain/simple/networks/{NETWORK}/token_price/{','.join(batch)}",
                {
                    "include_24hr_vol": "true",
                    "include_24hr_price_change": "true",
                    "include_total_reserve_in_usd": "true",
                },
            )
            attrs = ((data or {}).get("data") or {}).get("attributes") or {}
            for field_name, target in (
                ("token_prices", "price_usd"),
                ("h24_volume_usd", "vol_24h_usd"),
                ("h24_price_change_percentage", "change_24h_pct"),
                ("total_reserve_in_usd", "total_reserve_usd"),
            ):
                for addr, val in (attrs.get(field_name) or {}).items():
                    out.setdefault(_canon(addr, batch), {})[target] = _num(val)
        return out

    def top_pools(self, mint: str, sort: str | None = None) -> dict | None:
        """GET /onchain/networks/solana/tokens/{mint}/pools (top 20). Default sort ranks by liquidity AND
        24h volume, which can be dominated by pools whose liquidity is inflated; sort=h24_volume_usd_desc
        ranks by real trading activity instead."""
        return self.get(
            f"/onchain/networks/{NETWORK}/tokens/{mint}/pools",
            {"include": "base_token,quote_token,dex", "sort": sort},
        )

    def pool_ohlcv(self, pool: str, mint: str, hours: int = 168) -> dict | None:
        """GET /onchain/networks/solana/pools/{pool}/ohlcv/hour, priced in USD for `mint`'s side."""
        return self.get(
            f"/onchain/networks/{NETWORK}/pools/{pool}/ohlcv/hour",
            {"aggregate": 1, "limit": min(hours, 1000), "currency": "usd", "token": mint},
        )

    def close(self) -> None:
        self._http.close()


def _utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _num(v: Any) -> float | None:
    try:
        return None if v is None else float(v)
    except (TypeError, ValueError):
        return None


def _canon(addr: str, batch: list[str]) -> str:
    """CoinGecko may lowercase addresses in some responses; map back to the base58 mint we asked for."""
    for m in batch:
        if m == addr or m.lower() == addr.lower():
            return m
    return addr


def _retry_after(r: httpx.Response) -> float | None:
    try:
        return min(float(r.headers.get("retry-after", "")), 60.0)
    except ValueError:
        return None
