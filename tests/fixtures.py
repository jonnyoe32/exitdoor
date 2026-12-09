"""SYNTHETIC fixtures shaped like the documented CoinGecko onchain JSON:API responses.
Numbers are invented for unit tests only and are never shown as real market data."""
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58(raw: bytes) -> str:
    n, s = int.from_bytes(raw, "big"), ""
    while n:
        n, r = divmod(n, 58)
        s = _B58[r] + s
    return "1" * (len(raw) - len(raw.lstrip(b"\0"))) + s


MINT = b58(bytes([7] * 32))  # synthetic, valid-format pubkey
SOL = "So11111111111111111111111111111111111111112"
USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
JUNK = b58(bytes([9] * 32))


def pool(addr, base, quote, reserve, vol, base_px, quote_px, dex="raydium"):
    return {
        "id": f"solana_{addr}",
        "type": "pool",
        "attributes": {
            "address": addr, "name": "X / Y", "reserve_in_usd": str(reserve),
            "base_token_price_usd": str(base_px), "quote_token_price_usd": str(quote_px),
            "volume_usd": {"h24": str(vol)}, "pool_created_at": "2026-12-01T00:00:00Z",
        },
        "relationships": {
            "base_token": {"data": {"id": f"solana_{base}", "type": "token"}},
            "quote_token": {"data": {"id": f"solana_{quote}", "type": "token"}},
            "dex": {"data": {"id": dex, "type": "dex"}},
        },
    }


POOLS_RESP = {
    "data": [
        pool("PoolA", MINT, SOL, 200_000, 50_000, 0.010, 150.0),
        pool("PoolB", USDC, MINT, 100_000, 30_000, 1.0, 0.0101, dex="orca"),
        pool("PoolC", MINT, JUNK, 5_000_000_000, 10, 0.012, 99.0),    # fake liquidity vs junk token
        pool("PoolD", MINT, SOL, 500, 5, 0.0099, 150.0),              # below min pool reserve
        pool("Other", SOL, USDC, 9_999_999, 1, 150.0, 1.0),           # does not contain MINT
    ],
    "included": [
        {"id": f"solana_{MINT}", "type": "token", "attributes": {"symbol": "TEST", "name": "Test"}},
        {"id": f"solana_{SOL}", "type": "token", "attributes": {"symbol": "SOL"}},
        {"id": f"solana_{USDC}", "type": "token", "attributes": {"symbol": "USDC"}},
    ],
}


def ohlcv_resp(closes, start=1_790_000_000):
    rows = [[start + 3600 * i, c, c, c, c, 1000.0] for i, c in enumerate(closes)]
    return {"data": {"attributes": {"ohlcv_list": list(reversed(rows))}}}  # API returns newest first


PRICE_RESP = {
    "data": {"attributes": {
        "token_prices": {MINT: "0.01"}, "h24_volume_usd": {MINT: "80000"},
        "h24_price_change_percentage": {MINT: "-3.5"}, "total_reserve_in_usd": {MINT: "300000"},
    }}
}
