# ExitDoor report (wallet)

Wallet `HwifWi7UxBhwPwRGGQn2MRUv9aushiXwtkch5mUPLQNA` at Solana slot 479225093. Bankroll for sizing: $253.00.
Generated 2026-12-09 15:19 NZDT (2026-12-09T02:19:13Z).

**2 positions, $249.05 analysed. Estimated cost to exit everything now: $0.75. 58.7% of value is CAUTION or TRAPPED.** Verdicts: {'OK': 1, 'CAUTION': 1, 'TRAPPED': 0}. Unpriced tokens: 0.

| Token | Value | Verdict | Exit impact | Exit cost | Time to exit | Daily vol | 1-day VaR95 | Max size (binding cap) |
|---|---|---|---|---|---|---|---|---|
| SOL | $146.28 | **CAUTION** | 0.00% | $0.44 | 0.0 h | 6.5% | $15.65 | $47.28 (volatility) |
| USDC | $102.78 | **OK** | 0.00% | $0.31 | 0.0 h | 1.5% | $2.53 | $205.62 (volatility) |

## SOL `So11111111111111111111111111111111111111112`: CAUTION
- Deepest pool: SOL / USDC on orca (`Czfq3xZZDmsdGdUyrNLtRhGc47cXcZtLG4crryfu44zE`), liquidity $14,518,299.72, 41.1% of usable liquidity. Selling only there: 0.00% impact.
- Usable pools 6/38, total liquidity $35,348,043.71, 24h volume $139,258,994.13, price dispersion 0.13%, max drawdown over 168 hourly candles 26.2%.
- Ignored 32 pools paired with tokens outside the trusted list (claimed liquidity $9,678,197,558.08); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $360,694.32, volume $13,925,899.41, volatility $47.28. Trim suggested: $99.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 6 vs >= 1  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R2 total usable liquidity (USD): 35348043.71 vs 10000  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R3 est. price impact to sell whole position across pools: 1e-05 vs 0.15  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R4 est. price impact within comfort limit: 1e-05 vs 0.02  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.0 vs 1.0  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R6 daily volatility (hourly log returns x sqrt 24): 0.06505 vs 0.15  ← `/onchain/networks/solana/pools/Czfq3xZZDmsdGdUyrNLtRhGc47cXcZtLG4crryfu44zE/ohlcv/hour`
  - PASS R7 share of liquidity in the single deepest pool: 0.4107 vs 0.85  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - PASS R8 price dispersion across pools: 0.00131 vs 0.03  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools`
  - CAUTION R9 position <= recommended max size (binding cap: volatility): 146.28 vs 47.28  ← `/onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools + /onchain/networks/solana/pools/Czfq3xZZDmsdGdUyrNLtRhGc47cXcZtLG4crryfu44zE/ohlcv/hour`

## USDC `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`: OK
- Deepest pool: PYUSD / USDC on orca (`9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B`), liquidity $15,787,019.79, 38.4% of usable liquidity. Selling only there: 0.00% impact.
- Usable pools 8/37, total liquidity $41,095,038.82, 24h volume $161,961,864.53, price dispersion 0.14%, max drawdown over 168 hourly candles 1.4%.
- Ignored 27 pools paired with tokens outside the trusted list (claimed liquidity $53,396,357,676.13); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $419,337.13, volume $16,196,186.45, volatility $205.62. Trim suggested: $0.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 8 vs >= 1  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R2 total usable liquidity (USD): 41095038.82 vs 10000  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R3 est. price impact to sell whole position across pools: 1e-05 vs 0.15  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R4 est. price impact within comfort limit: 1e-05 vs 0.02  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.0 vs 1.0  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R6 daily volatility (hourly log returns x sqrt 24): 0.01496 vs 0.15  ← `/onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`
  - PASS R7 share of liquidity in the single deepest pool: 0.3842 vs 0.85  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R8 price dispersion across pools: 0.00144 vs 0.03  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R9 position <= recommended max size (binding cap: volatility): 102.78 vs 205.62  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools + /onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`

## Assumptions
- Exit depth only counts pools paired with SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL or JUP (extend with TRUSTED_QUOTES).
- Price impact: constant-product (x·y=k) on the token side of each pool (half its USD liquidity); concentrated-liquidity pools may differ. Sells split across pools as one combined pool (ideal router).
- Fee per swap assumed 30.0 bps. VaR = 1.645 × daily vol × value (normal, 1-day, 95%).
- Thresholds: {"max_exit_slippage": 0.02, "trapped_slippage": 0.15, "participation": 0.1, "max_days_to_exit": 1.0, "risk_pct": 0.02, "fee_bps": 30.0, "min_pool_reserve_usd": 1000, "min_total_reserve_usd": 10000, "single_pool_share": 0.85, "max_price_dispersion": 0.03, "max_daily_vol": 0.15, "z_95": 1.645, "extra_trusted_quotes": []}
- 7 CoinGecko API calls, RPC calls: getBalance, getTokenAccountsByOwner, getTokenAccountsByOwner.

_Data provided by CoinGecko API (onchain data via GeckoTerminal). Holdings read from Solana mainnet RPC._  
_Estimates from a constant-product model and public market data. Not financial advice; not a quote._