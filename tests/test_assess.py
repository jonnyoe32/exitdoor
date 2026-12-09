import pytest
from fixtures import MINT, POOLS_RESP, PRICE_RESP, ohlcv_resp

from exitdoor.analyzer import assess, parse_ohlcv, parse_pools
from exitdoor.config import RiskSettings


def test_parse_pools_side_and_meta():
    pools, meta = parse_pools(POOLS_RESP, MINT)
    assert meta["symbol"] == "TEST"
    assert [p["address"] for p in pools] == ["PoolA", "PoolB", "PoolC", "PoolD"]
    b = next(p for p in pools if p["address"] == "PoolB")
    assert b["side"] == "quote" and b["price_usd"] == pytest.approx(0.0101) and b["pair_symbol"] == "USDC"


def test_parse_ohlcv_sorted_oldest_first():
    c = parse_ohlcv(ohlcv_resp([1, 2, 3]))
    assert [r[4] for r in c] == [1, 2, 3]
    assert parse_ohlcv(None) == []


def _run(value, closes=None, bankroll=10_000, rs=None):
    pools, meta = parse_pools(POOLS_RESP, MINT)
    candles = parse_ohlcv(ohlcv_resp(closes or [0.01 * (1 + 0.002 * ((-1) ** i)) for i in range(48)]))
    price = {"price_usd": 0.01, "vol_24h_usd": 80_000}
    return assess(MINT, meta["symbol"], None, value, price, pools, candles, bankroll, rs or RiskSettings())


def test_fake_and_tiny_liquidity_excluded():
    r = _run(1_000)
    m = r["metrics"]
    assert m["usable_pools"] == 2                      # A and B only
    assert m["total_reserve_usd"] == pytest.approx(300_000)
    assert m["untrusted_pools"] == 1 and m["untrusted_claimed_reserve_usd"] == pytest.approx(5e9)
    assert m["volume_24h_usd"] == pytest.approx(80_000)
    assert m["exit_impact_all_pools"] == pytest.approx(1_000 / 151_000)
    assert m["deepest_pool"]["address"] == "PoolA"


def test_small_position_ok():
    r = _run(500)
    assert r["verdict"] == "OK", r["reasons"]


def test_big_position_caution_then_trapped():
    assert _run(5_000)["verdict"] == "CAUTION"          # > 2% impact
    big = _run(60_000)                                  # impact 60k/210k > 15%
    assert big["verdict"] == "TRAPPED"
    assert any(e["rule"] == "R3" and not e["passed"] for e in big["decision_log"])


def test_no_trusted_pools_is_trapped():
    pools, _ = parse_pools(POOLS_RESP, MINT)
    only_junk = [p for p in pools if p["address"] == "PoolC"]
    r = assess(MINT, "TEST", None, 100, {}, only_junk, [], 1_000, RiskSettings())
    assert r["verdict"] == "TRAPPED" and r["metrics"]["exit_cost_usd"] == 100


def test_every_rule_has_source_and_threshold():
    for e in _run(5_000)["decision_log"]:
        assert e["source"].startswith("/onchain/networks/solana/")
        assert e["threshold"] is not None


def test_recommended_size_respects_binding_cap():
    r = _run(1_000)
    caps = r["sizing"]["caps_usd"]
    assert r["sizing"]["recommended_max_usd"] == pytest.approx(min(caps.values()))
