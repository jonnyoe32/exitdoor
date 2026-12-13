# ExitDoor

**Can you actually get out?** ExitDoor reads a Solana wallet (or a position you're planning), prices every token with **CoinGecko API onchain data**, and tells you what it would really cost to sell, how long it would take, and how big the position should be. Every verdict comes with a decision log that names the rule, the threshold and the CoinGecko endpoint behind the number.

Built for the Superteam × CoinGecko **Long Tail** hackathon, Trading & Financial Markets track.

> Read-only. ExitDoor never asks you to sign or send a transaction. Estimates, not quotes. Not financial advice.

## Demo video (2 min 39 s)

[**Watch the demo on YouTube**](https://youtu.be/YI3eucGTJXs) (or download [exitdoor-demo.mp4](https://github.com/jonnyoe32/exitdoor/releases/download/v0.1.0/exitdoor-demo.mp4) from the GitHub Release, 1080p, with captions in [`video/exitdoor-demo.srt`](video/exitdoor-demo.srt)). Recorded from the real web UI and CLI against live CoinGecko onchain data and Solana mainnet on 9 Dec 2026: a wallet scan, the per-token decision log, the fake-liquidity filter, plan mode and the test run.

[![ExitDoor wallet scan](docs/screenshots/01_wallet_CXzn_ui.png)](https://youtu.be/YI3eucGTJXs)

## Who it's for and why

Long-tail Solana traders get hurt less by price than by **exit liquidity**. The chart says your bag is worth $2,000. The pool says you'll get $1,600 if you sell it all now, and nobody has traded it in 24 hours. ExitDoor answers four questions per position:

1. **Exit cost:** estimated price impact plus fees to sell the whole position now, across every pool that pairs it with a trusted asset.
2. **Time to exit:** how long to get out if you are at most 10% of 24h volume.
3. **Risk:** daily volatility from hourly candles, max drawdown, and 1-day 95% VaR.
4. **Size:** the largest position that passes three caps: liquidity (≤2% impact), volume (out within a day) and volatility (VaR ≤ 2% of bankroll). It names whichever cap binds and how much to trim.

It also catches **fake liquidity**. Pools that pair a token against a junk token can claim huge `reserve_in_usd` (in testing, some SOL pairs against unknown tokens claimed billions). ExitDoor counts only pools paired with SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL or JUP, and it reports what it ignored.

## Quick start (about 2 minutes)

```bash
git clone https://github.com/jonnyoe32/exitdoor.git && cd exitdoor
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add COINGECKO_API_KEY (free Demo key works; hackathon Analyst key: COINGECKO_PLAN=pro)

# CLI
python -m exitdoor token JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN --size-usd 5000 --bankroll 20000
python -m exitdoor wallet <ANY_SOLANA_WALLET_ADDRESS>

# Web UI (Phantom connect or paste an address)
uvicorn exitdoor.web:app --port 8000   # open http://localhost:8000

# Tests (offline, mocked HTTP)
pytest -q
```

Each run writes `reports/<time>_<mode>_<id>.json` and `.md`, and appends one line per position to `reports/decisions.jsonl`.

## How CoinGecko API is used

CoinGecko data is the product: every price, depth, volume and volatility number comes from these Solana onchain endpoints (network id `solana`):

| Endpoint | What ExitDoor takes from it |
|---|---|
| `GET /onchain/simple/networks/solana/token_price/{addresses}` (batched, 30 per call) | USD price, 24h volume, 24h change and total reserve for every holding. Tokens with no price are listed as "unpriced: treat as unexitable". |
| `GET /onchain/networks/solana/tokens/{mint}/pools?include=base_token,quote_token,dex` (default ranking, plus `sort=h24_volume_usd_desc` when the default top 20 doesn't capture most of the token's liquidity; results merged) | Top pools per token: `reserve_in_usd`, `volume_usd.h24`, our token's side and price in each pool, the counterparty token and the DEX. These drive exit impact, time to exit, concentration, price dispersion and the fake-liquidity filter. |
| `GET /onchain/networks/solana/pools/{pool}/ohlcv/hour?token={mint}&limit=168` | 7 days of hourly candles from the deepest trusted pool, used for volatility, drawdown, VaR and the volatility size cap. |

Calls are paced to 30 requests/min on the Demo plan (250 on Pro), cached for 60 seconds, and retried with backoff (honouring `Retry-After`) on HTTP 429/5xx. Solana RPC 429s are retried the same way. Every call (path, params, HTTP status, UTC time) is logged into the report. The API key stays on the server and is never written to logs or reports. The UI and reports show "Data provided by CoinGecko API (onchain data via GeckoTerminal)", following the attribution guide.

## How Solana is used

* **Onchain holdings:** wallet mode reads SOL (`getBalance`) and every SPL Token **and Token-2022** balance (`getTokenAccountsByOwner`, jsonParsed) directly from Solana mainnet JSON-RPC, at a recorded slot.
* **Wallet connect:** the web UI can connect **Phantom** to read your public key. ExitDoor never requests a signature.
* **Solana DEX liquidity:** the risk model works on Solana pools (Raydium, Orca, Meteora, PumpSwap…) returned by CoinGecko, using SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL and JUP as trusted counterparties.

## How the numbers are computed

| Metric | Formula |
|---|---|
| Exit impact | Constant-product: `trade / (D + trade)`, where `D` = half the USD liquidity of all trusted pools (the token's side). Selling across pools is treated as one combined pool (an ideal router). The deepest-pool-only figure is shown too. |
| Entry impact (plan mode) | `trade / D` |
| Exit cost | `value × (exit impact + fee)`, with a 30 bps fee per swap assumed (we did not find pool fee tiers in the pools response) |
| Time to exit | `value / (10% × 24h volume of trusted pools)` |
| Daily vol | sample stdev of hourly log returns × √24 |
| VaR95 1-day | `1.645 × daily vol × value`, capped at value |
| Size caps | liquidity `0.02·D/0.98` · volume `10% × 24h vol × 1 day` · volatility `bankroll × 2% / (1.645 × daily vol)` |

The CPMM formula is checked against explicit x·y=k pool maths in `tests/test_risk.py`. Concentrated-liquidity pools can be deeper or shallower near the price, so treat the output as an estimate. All thresholds are in `.env.example` and printed in every report.

### Decision rules

| Rule | Check | Fails to |
|---|---|---|
| R1 | at least one trusted pool ≥ $1k liquidity | TRAPPED |
| R2 | trusted liquidity ≥ $10k | CAUTION |
| R3 | exit impact ≤ 15% | TRAPPED |
| R4 | exit impact ≤ 2% | CAUTION |
| R5 | time to exit ≤ 1 day (zero volume → TRAPPED) | CAUTION / TRAPPED |
| R6 | daily vol ≤ 15% | CAUTION |
| R7 | deepest pool holds ≤ 85% of liquidity | CAUTION |
| R8 | price dispersion across pools ≤ 3% | CAUTION |
| R9 | position ≤ recommended max size | CAUTION |

## Screenshots

Captured from live runs against the CoinGecko Demo API and Solana mainnet on 9 Dec 2026 (NZDT):

1. ![Wallet scan: memecoin-heavy wallet with decision logs](docs/screenshots/01_wallet_CXzn_ui.png)
   Wallet `CXzn…Ci8H`: GTA6 and SHARKBUX CAUTION, Bluenami and chan TRAPPED, with the decision logs and the "ignored pools" line.
2. ![Plan mode: $5,000 into SOL](docs/screenshots/02_plan_SOL_5000_ui.png)
   Plan mode for $5,000 of SOL with no bankroll set: OK, 0.03% exit impact, and 32 untrusted-paired pools ignored (claimed $9.68B). With `--bankroll 20000` the volatility cap turns on and the same plan becomes CAUTION (max size about $3,735), which is what the demo video shows.
3. ![Wallet scan: USDC plus small tokens](docs/screenshots/03_wallet_HgcT_ui.png)
   Wallet `HgcT…cxbZ`: USDC OK, FOLD CAUTION on 94% daily volatility, plus an unpriced token.

Text versions of the same runs are in `docs/samples/`.

## Project layout

```
exitdoor/
  cg_client.py   CoinGecko client (demo/pro base URL + header, throttle, cache, call log)
  solana_rpc.py  Solana JSON-RPC holdings reader (SPL + Token-2022), base58 validation
  risk.py        pure maths: impact, caps, vol, VaR, dispersion
  analyzer.py    parse CoinGecko responses, apply rules R1–R9, build reports
  report.py      Markdown/JSON reports + decisions.jsonl
  cli.py, web.py, static/index.html
tests/           27 offline tests with synthetic fixtures (mocked HTTP)
scripts/demo.sh  demo run used in the video
```

## Built during the hackathon

ExitDoor is a new project, written from scratch during the Long Tail hackathon (after 1 Dec 2026). The risk habits behind it (net-of-fees edge, slippage buffers, hard size caps, a decision log for every trade) come from the author's own paper-trading bots, but no code was reused.

## Limitations

* CPMM approximation, as noted above. No routing simulation and no live quotes.
* The trusted-counterparty list is deliberately short. Extend it with `TRUSTED_QUOTES`.
* Wallets with hundreds of tokens use about 2 CoinGecko calls per analysed token. `MAX_TOKENS` defaults to 15, with the largest holdings first.
* The public Solana RPC can rate-limit big wallets. Set `SOLANA_RPC_URL` to your own.

Data provided by [CoinGecko API](https://www.coingecko.com/en/api?utm_source=exitdoor&utm_medium=referral). MIT licence.
