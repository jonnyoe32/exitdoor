# Long Tail submission draft: ExitDoor (Trading & Financial Markets track)

DRAFT. NOT SUBMITTED. Jon reviews and submits it himself.
Submit at: https://superteam.fun/earn/listing/long-tail-trading-and-financial-markets-with-coingecko-data
Deadline: 15 Dec 2026 23:59 UTC = **Tue 16 Dec 2026, 12:59pm NZDT**. Winners are announced 22 Dec.

---

**1. Public GitHub repository**
https://github.com/jonnyoe32/exitdoor
(Public and live since Mon 14 Dec 2026, NZDT. Checked without login: repo page and README load.)

**2. Demo video (≤3 min, link-viewable)**
Video is made: `video/exitdoor-demo.mp4` (2 min 39 s, 1080p, English voiceover, real UI and CLI on live data, captions in `video/exitdoor-demo.srt`).
The form asks for YouTube, Loom or X. Recommended: upload `video/exitdoor-demo.mp4` to YouTube as **Unlisted** (or Loom) and paste that link here.
Fallback link (GitHub Release v0.1.0, live 14 Dec 2026; the form lists YouTube, Loom or X, so prefer the YouTube/Loom link): https://github.com/jonnyoe32/exitdoor/releases/download/v0.1.0/exitdoor-demo.mp4
**Video link (paste this): https://youtu.be/YI3eucGTJXs** (unlisted on YouTube, checked viewable 14 Dec 2026)

**3. Project name and one-line pitch**
ExitDoor: paste or connect a Solana wallet and see what it would really cost to get out of every position, how long it would take, and how big each position should be. Every verdict is traced to CoinGecko onchain data.

**4. What role does CoinGecko API play in your project?**
CoinGecko is the whole data layer. For every holding, ExitDoor batches `/onchain/simple/networks/solana/token_price` for price, 24h volume and total reserve. It then pulls the token's top pools from `/onchain/networks/solana/tokens/{mint}/pools`, both in the default ranking and ranked by 24h volume, and merges them. From these it takes reserve_in_usd, h24 volume, our token's price and side in each pool, the counterparty token and the DEX. Finally it pulls 7 days of hourly `/pools/{pool}/ohlcv/hour` from the deepest trusted pool. From those it computes:
- exit price impact and cost across all trusted pools (constant-product model, unit-tested against explicit x·y=k maths);
- time to exit at 10% of volume;
- daily volatility, max drawdown and 1-day VaR;
- price dispersion between pools;
- a recommended max position size with the binding cap named (liquidity, volume or volatility).

It also filters fake liquidity: pools paired with tokens outside a trusted list (SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL, JUP) are excluded and reported. In a live run on 9 Dec 2026, SOL's pool list (both rankings) had 32 pools paired with untrusted tokens, claiming $9.68B of liquidity, against $35.3M in pools paired with USDC and other trusted assets. Every number in a report links to the endpoint call that produced it, and the call log (path, params, status, UTC time) ships with every report.

**5. How does your project use Solana?**
Wallet mode reads holdings straight from Solana mainnet JSON-RPC: SOL via getBalance, and every SPL Token and Token-2022 balance via getTokenAccountsByOwner, at a recorded slot. The web UI can connect Phantom to get the user's public key (read-only, no signatures). The risk model runs on Solana DEX pools (Orca, Raydium, Meteora, PumpSwap and others) returned by CoinGecko, with SOL, USDC, USDT, PYUSD and Solana LSTs as trusted counterparties, so the answer reflects the liquidity you'd actually sell into on Solana.

**6. Team members' X handles** (REQUIRED field on the form; you have no personal X account)
Suggested honest answer: `No X account. Solo builder: Jon Ed, GitHub @jonnyoe32.`
[JON TO CONFIRM: the field is free text, so this should be accepted, but I can't test the form without submitting. If the form rejects it, create a free X account (even a project one) and enter its handle. I did not create one for you.]

**7. Any feedback on building with CoinGecko API? (optional)**
- JSON:API `include=base_token,quote_token,dex` on the pools endpoint made it easy to tell which side of each pool our token was on, and saved calls.
- The pools endpoint's default sort (liquidity + 24h volume) puts pools with inflated reserve_in_usd at the top for big tokens like USDC and SOL. In our test only 1 of USDC's default top 20 was paired with a trusted asset, while `sort=h24_volume_usd_desc` returned 10. We now merge both rankings. A liquidity figure restricted to trusted quote assets, or a flag, would help risk tools.
- It would help to have the pool fee tier in the pools response; we had to assume 30 bps.
- Some long-tail tokens have only a handful of hourly candles, so volatility can't be estimated for them. We show "n/a" and flag it.
[JON: edit to match your own experience.]

---

## Real example output (live CoinGecko Demo API + Solana mainnet, 9 Dec 2026)

**Wallet scan, `CXznDhkLaeeErYpRWW5GioD6RowJgiinGJ8R3yL7Ci8H`** (30 holdings, 15:18 NZDT). Full report: `docs/samples/wallet_CXzn_2026-12-09.md`. Screenshot: `docs/screenshots/01_wallet_CXzn_ui.png`.

> 5 positions, $598.92 analysed. Estimated cost to exit everything now: $44.18. 98.6% of value is CAUTION or TRAPPED. Verdicts: OK 1, CAUTION 2, TRAPPED 2. Unpriced tokens: 7.

| Token | Value | Verdict | Exit impact | Exit cost | Time to exit | Daily vol | Max size (binding cap) |
|---|---|---|---|---|---|---|---|
| GTA6 | $557.87 | CAUTION | 5.99% | $35.08 | 4.8 h | 16.8% | $44.16 (volatility) |
| SHARKBUX | $12.42 | CAUTION | 0.90% | $0.15 | 22.5 d | 8.7% | $0.55 (volume) |
| Bluenami | $11.28 | TRAPPED | 1.68% | $0.22 | never (no volume) | n/a | $0.00 (volume) |
| chan | $8.70 | TRAPPED | 100.00% | $8.70 | 22.6 d | n/a | $0.00 (liquidity) |
| USDC | $8.65 | OK | 0.00% | $0.03 | 0.0 h | 1.5% | $495.14 (volatility) |

**Wallet scan, `HgcTvwZDpwLFf5LHsuvmMu4hApaA1WEKeWr2zHEgcxbZ`** (15 holdings, mostly Token-2022). `docs/samples/wallet_HgcT_2026-12-09.md`, `docs/screenshots/03_wallet_HgcT_ui.png`.
USDC $222.10 OK · FOLD $78.83 CAUTION (daily vol 94%, so max size $5.01) · Mio $44.78 CAUTION · 401K9 $40.56 CAUTION (both: too few hourly candles for volatility). 1 token had no CoinGecko onchain price.

**Wallet scan, `HwifWi7UxBhwPwRGGQn2MRUv9aushiXwtkch5mUPLQNA`** (SOL + USDC). `docs/samples/wallet_Hwif_2026-12-09.md`.
SOL $146.28 CAUTION (only R9: the volatility size cap of $47, set by the 2%-of-bankroll VaR budget) · USDC $102.78 OK. Exit cost for everything: $0.75.

**Plan mode, SOL, $5,000, no bankroll.** `docs/samples/plan_SOL_5000_2026-12-09.md`, `docs/screenshots/02_plan_SOL_5000_ui.png`.
SOL OK. Exit impact 0.03%, exit cost $16.41, round trip $32.83. Usable pools 6/38. Ignored 32 pools paired with untrusted tokens (claimed liquidity $9.68B).

### Pre-submit checklist
- [ ] Run `pytest -q` (27 should pass) and `scripts/demo.sh <your wallet>` with your key.
- [ ] Screenshots are in `docs/screenshots/` (3 captured). Retake any you don't like.
- [ ] `git status` shows `.env` is NOT listed (it is gitignored).
- [ ] The repo is public, and the video is viewable by anyone with the link.
- [ ] Optional: build-in-public posts from `docs/BUILD_IN_PUBLIC.md`.
