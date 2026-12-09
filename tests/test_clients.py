import httpx
import pytest
from fixtures import MINT, PRICE_RESP

from exitdoor.cg_client import CoinGecko, CoinGeckoError
from exitdoor.solana_rpc import TOKEN_2022_PROGRAM, TOKEN_PROGRAM, SolanaRPC, is_pubkey


def _cg(handler, plan):
    return CoinGecko("k-test", plan, rpm=6000, transport=httpx.MockTransport(handler))


@pytest.mark.parametrize("plan,host,header", [("demo", "api.coingecko.com", "x-cg-demo-api-key"),
                                              ("pro", "pro-api.coingecko.com", "x-cg-pro-api-key")])
def test_plan_selects_base_and_header(plan, host, header):
    seen = {}

    def h(req):
        seen["host"], seen["hdr"], seen["path"] = req.url.host, req.headers.get(header), req.url.path
        return httpx.Response(200, json=PRICE_RESP)

    out = _cg(h, plan).token_prices([MINT])
    assert seen["host"] == host and seen["hdr"] == "k-test"
    assert seen["path"].endswith(f"/onchain/simple/networks/solana/token_price/{MINT}")
    assert out[MINT]["price_usd"] == 0.01 and out[MINT]["change_24h_pct"] == -3.5


def test_key_never_in_call_log_and_cache_works():
    n = {"c": 0}

    def h(req):
        n["c"] += 1
        return httpx.Response(200, json=PRICE_RESP)

    cg = _cg(h, "demo")
    cg.token_prices([MINT]); cg.token_prices([MINT])
    assert n["c"] == 1 and cg.calls[1].cached
    assert "k-test" not in repr(cg) and "k-test" not in str([vars(c) for c in cg.calls])


def test_missing_key_and_http_error():
    with pytest.raises(CoinGeckoError):
        CoinGecko("", "demo")
    cg = _cg(lambda r: httpx.Response(401, json={"status": {"error_message": "bad key"}}), "demo")
    with pytest.raises(CoinGeckoError):
        cg.token_prices([MINT])


def test_rpc_holdings_aggregates_programs():
    owner = "4cRLV1fwRVEmgcakJsGNqYd58qrLecXcSKiV8bUkgi2U"

    def acct(mint, ui):
        return {"account": {"data": {"parsed": {"info": {"mint": mint, "tokenAmount": {"uiAmountString": ui, "decimals": 6}}}}}}

    def h(req):
        import json
        body = json.loads(req.content)
        if body["method"] == "getBalance":
            return httpx.Response(200, json={"jsonrpc": "2.0", "id": 1, "result": {"context": {"slot": 7}, "value": 2_500_000_000}})
        prog = body["params"][1]["programId"]
        vals = [acct(MINT, "5"), acct(MINT, "1.5"), acct("Zero", "0")] if prog == TOKEN_PROGRAM else [acct("T22", "3")]
        assert prog in (TOKEN_PROGRAM, TOKEN_2022_PROGRAM)
        return httpx.Response(200, json={"jsonrpc": "2.0", "id": 1, "result": {"value": vals}})

    hs, slot = SolanaRPC("http://rpc.test", transport=httpx.MockTransport(h)).holdings(owner)
    d = {x.mint: x for x in hs}
    assert slot == 7 and d["So11111111111111111111111111111111111111112"].amount == 2.5
    assert d[MINT].amount == 6.5 and d[MINT].accounts == 2 and d["T22"].program == "token-2022"
    assert "Zero" not in d


def test_pubkey_validation():
    assert is_pubkey("So11111111111111111111111111111111111111112")
    assert not is_pubkey("0xabc") and not is_pubkey("not-a-key")


def test_rpc_retries_on_429_then_succeeds():
    import json
    from exitdoor import solana_rpc
    calls = {"n": 0}

    def h(req):
        calls["n"] += 1
        if calls["n"] <= 2:
            return httpx.Response(429, text="Too many requests", headers={"retry-after": "0"})
        body = json.loads(req.content)
        if body["method"] == "getBalance":
            return httpx.Response(200, json={"result": {"context": {"slot": 3}, "value": 1_000_000_000}})
        return httpx.Response(200, json={"result": {"value": []}})

    hs, slot = SolanaRPC("http://rpc.test", transport=httpx.MockTransport(h)).holdings(
        "4cRLV1fwRVEmgcakJsGNqYd58qrLecXcSKiV8bUkgi2U")
    assert slot == 3 and hs[0].amount == 1.0 and calls["n"] >= 3


def test_cg_honours_retry_after_on_429(monkeypatch):
    import exitdoor.cg_client as cgc
    slept = []
    monkeypatch.setattr(cgc.time, "sleep", lambda s: slept.append(s))
    n = {"c": 0}

    def h(req):
        n["c"] += 1
        if n["c"] == 1:
            return httpx.Response(429, json={}, headers={"retry-after": "7"})
        from fixtures import PRICE_RESP
        return httpx.Response(200, json=PRICE_RESP)

    out = _cg(h, "demo").token_prices([MINT])
    assert out[MINT]["price_usd"] == 0.01 and 7 in slept
