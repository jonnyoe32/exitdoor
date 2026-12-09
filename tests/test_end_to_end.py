"""Whole pipeline (RPC -> CoinGecko -> assess -> report) on mocked HTTP with synthetic fixtures."""
import json

import httpx
from fixtures import MINT, POOLS_RESP, PRICE_RESP, ohlcv_resp

from exitdoor.analyzer import Analyzer
from exitdoor.cg_client import CoinGecko
from exitdoor.config import AppSettings
from exitdoor.report import save, to_markdown
from exitdoor.solana_rpc import SolanaRPC

OWNER = "4cRLV1fwRVEmgcakJsGNqYd58qrLecXcSKiV8bUkgi2U"
from fixtures import b58
UNPRICED = b58(bytes([3] * 32))


def cg_handler(req):
    p = req.url.path
    if "/token_price/" in p:
        return httpx.Response(200, json=PRICE_RESP)
    if p.endswith(f"/tokens/{MINT}/pools"):
        return httpx.Response(200, json=POOLS_RESP)
    if "/ohlcv/hour" in p:
        assert req.url.params["token"] == MINT
        return httpx.Response(200, json=ohlcv_resp([0.01 + 0.0001 * (i % 3) for i in range(72)]))
    return httpx.Response(404, json={})


def rpc_handler(req):
    m = json.loads(req.content)["method"]
    if m == "getBalance":
        return httpx.Response(200, json={"result": {"context": {"slot": 1}, "value": 0}})
    info = lambda mint, ui: {"account": {"data": {"parsed": {"info": {"mint": mint, "tokenAmount": {"uiAmountString": ui, "decimals": 6}}}}}}
    vals = [info(MINT, "100000"), info(UNPRICED, "42")] if json.loads(req.content)["params"][1]["programId"].startswith("Tokenkeg") else []
    return httpx.Response(200, json={"result": {"value": vals}})


def test_wallet_pipeline(tmp_path):
    s = AppSettings(coingecko_api_key="SECRET-TEST-KEY", reports_dir=str(tmp_path))
    an = Analyzer(s, cg=CoinGecko("SECRET-TEST-KEY", "demo", 6000, transport=httpx.MockTransport(cg_handler)),
                  rpc=SolanaRPC("http://rpc", transport=httpx.MockTransport(rpc_handler)))
    rep = an.wallet(OWNER)
    assert rep["summary"]["positions_analysed"] == 1
    r = rep["results"][0]
    assert r["symbol"] == "TEST" and r["value_usd"] == 1_000.0
    assert rep["unpriced"][0]["mint"] == UNPRICED
    md = to_markdown(rep)
    assert "CoinGecko" in md and "Decision log" in md
    j, m = save(rep, str(tmp_path))
    assert (tmp_path / "decisions.jsonl").read_text().count("\n") == 1
    assert "SECRET-TEST-KEY" not in open(j).read() + open(m).read()  # key not persisted


def test_token_plan_mode_round_trip():
    s = AppSettings(coingecko_api_key="k")
    an = Analyzer(s, cg=CoinGecko("SECRET-TEST-KEY", "demo", 6000, transport=httpx.MockTransport(cg_handler)),
                  rpc=SolanaRPC("http://rpc", transport=httpx.MockTransport(rpc_handler)))
    rep = an.token(MINT, 2_000)
    m = rep["results"][0]["metrics"]
    assert m["round_trip_cost_usd"] > m["exit_cost_usd"] > 0
    assert "volatility" not in rep["results"][0]["sizing"]["caps_usd"]  # no bankroll -> no VaR cap


def test_second_pool_ranking_merged_when_default_is_crowded():
    import copy
    from fixtures import pool, SOL, USDC
    default = copy.deepcopy(POOLS_RESP)           # 5 pools; A and B trusted
    vols = {"data": [pool("PoolE", MINT, USDC, 80_000, 90_000, 0.0102, 1.0, dex="meteora"),
                     pool("PoolA", MINT, SOL, 200_000, 50_000, 0.010, 150.0)], "included": POOLS_RESP["included"]}
    sorts = []

    def cg(req):
        p = req.url.path
        if "/token_price/" in p:
            return httpx.Response(200, json=PRICE_RESP)
        if p.endswith("/pools"):
            s = req.url.params.get("sort")
            sorts.append(s)
            return httpx.Response(200, json=vols if s == "h24_volume_usd_desc" else default)
        if "/ohlcv/hour" in p:
            return httpx.Response(200, json=ohlcv_resp([0.01] * 48))
        return httpx.Response(404, json={})

    an = Analyzer(AppSettings(coingecko_api_key="k"), cg=CoinGecko("k", "demo", 6000, transport=httpx.MockTransport(cg)),
                  rpc=SolanaRPC("http://rpc", transport=httpx.MockTransport(rpc_handler)))
    price = {"price_usd": 0.01, "total_reserve_usd": 10_000_000}   # token-level reserve >> what default list shows
    pools, _ = an._pools_for(MINT, price)
    assert sorts == [None, "h24_volume_usd_desc"]
    assert sorted(p["address"] for p in pools) == ["PoolA", "PoolB", "PoolC", "PoolD", "PoolE"]

    an.cg._cache.clear()
    sorts.clear()
    pools, _ = an._pools_for(MINT, {"price_usd": 0.01, "total_reserve_usd": 300_000})  # default covers it, <20 pools
    assert sorts == [None]
