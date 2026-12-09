# ExitDoor report (wallet)

Wallet `HgcTvwZDpwLFf5LHsuvmMu4hApaA1WEKeWr2zHEgcxbZ` at Solana slot 479224995. Bankroll for sizing: $387.73.
Generated 2026-12-09 15:18 NZDT (2026-12-09T02:18:58Z).

**4 positions, $386.27 analysed. Estimated cost to exit everything now: $2.08. 42.5% of value is CAUTION or TRAPPED.** Verdicts: {'OK': 1, 'CAUTION': 3, 'TRAPPED': 0}. Unpriced tokens: 1.

| Token | Value | Verdict | Exit impact | Exit cost | Time to exit | Daily vol | 1-day VaR95 | Max size (binding cap) |
|---|---|---|---|---|---|---|---|---|
| USDC | $222.10 | **OK** | 0.00% | $0.67 | 0.0 h | 1.5% | $5.47 | $315.12 (volatility) |
| FOLD | $78.83 | **CAUTION** | 0.50% | $0.63 | 0.1 h | 94.2% | $78.83 | $5.01 (volatility) |
| Mio | $44.78 | **CAUTION** | 0.70% | $0.45 | 0.1 h | n/a | n/a | $129.24 (liquidity) |
| 401K9 | $40.56 | **CAUTION** | 0.51% | $0.33 | 0.0 h | n/a | n/a | $163.08 (liquidity) |

## USDC `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`: OK
- Deepest pool: PYUSD / USDC on orca (`9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B`), liquidity $15,787,019.79, 38.4% of usable liquidity. Selling only there: 0.00% impact.
- Usable pools 8/37, total liquidity $41,095,038.82, 24h volume $161,961,864.53, price dispersion 0.14%, max drawdown over 168 hourly candles 1.4%.
- Ignored 27 pools paired with tokens outside the trusted list (claimed liquidity $53,396,357,676.13); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $419,337.13, volume $16,196,186.45, volatility $315.12. Trim suggested: $0.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 8 vs >= 1  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R2 total usable liquidity (USD): 41095038.82 vs 10000  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R3 est. price impact to sell whole position across pools: 1e-05 vs 0.15  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R4 est. price impact within comfort limit: 1e-05 vs 0.02  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.0 vs 1.0  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R6 daily volatility (hourly log returns x sqrt 24): 0.01496 vs 0.15  ← `/onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`
  - PASS R7 share of liquidity in the single deepest pool: 0.3842 vs 0.85  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R8 price dispersion across pools: 0.00144 vs 0.03  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R9 position <= recommended max size (binding cap: volatility): 222.1 vs 315.12  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools + /onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`

## FOLD `E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump`: CAUTION
- Deepest pool: FOLD / SOL on pumpswap (`7X13sNKSTbmhTwDGcSBHJhVNWwRkFf3J1rEqVrzvZh2y`), liquidity $31,136.60, 100.0% of usable liquidity. Selling only there: 0.50% impact.
- Usable pools 1/13, total liquidity $31,136.60, 24h volume $142,857.07, price dispersion n/a, max drawdown over 168 hourly candles 81.1%.
- Ignored 6 pools paired with tokens outside the trusted list (claimed liquidity $21,306.50); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $317.72, volume $14,285.71, volatility $5.01. Trim suggested: $73.82.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 1 vs >= 1  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - PASS R2 total usable liquidity (USD): 31136.6 vs 10000  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.00504 vs 0.15  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - PASS R4 est. price impact within comfort limit: 0.00504 vs 0.02  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.006 vs 1.0  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - CAUTION R6 daily volatility (hourly log returns x sqrt 24): 0.94167 vs 0.15  ← `/onchain/networks/solana/pools/7X13sNKSTbmhTwDGcSBHJhVNWwRkFf3J1rEqVrzvZh2y/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 1.0 vs 0.85  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - PASS R8 price dispersion across pools: None vs 0.03  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools`
  - CAUTION R9 position <= recommended max size (binding cap: volatility): 78.83 vs 5.01  ← `/onchain/networks/solana/tokens/E25hS13Q4vNntgEpP8wDdZqBLPU6HbueqMnSTjbepump/pools + /onchain/networks/solana/pools/7X13sNKSTbmhTwDGcSBHJhVNWwRkFf3J1rEqVrzvZh2y/ohlcv/hour`

## Mio `GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump`: CAUTION
- Deepest pool: Mio / SOL on pumpswap (`E6G516SEPHVtEMJ3wg6CEc3wQuSgcs49Dws3c1wKeBVQ`), liquidity $12,665.53, 100.0% of usable liquidity. Selling only there: 0.70% impact.
- Usable pools 1/2, total liquidity $12,665.53, 24h volume $127,231.46, price dispersion n/a, max drawdown over 4 hourly candles 3.8%.
- Size caps: liquidity $129.24, volume $12,723.15. Trim suggested: $0.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 1 vs >= 1  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R2 total usable liquidity (USD): 12665.53 vs 10000  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.00702 vs 0.15  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R4 est. price impact within comfort limit: 0.00702 vs 0.02  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.004 vs 1.0  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - CAUTION R6 daily volatility (hourly log returns x sqrt 24): None vs 0.15  ← `/onchain/networks/solana/pools/E6G516SEPHVtEMJ3wg6CEc3wQuSgcs49Dws3c1wKeBVQ/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 1.0 vs 0.85  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R8 price dispersion across pools: None vs 0.03  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools`
  - PASS R9 position <= recommended max size (binding cap: liquidity): 44.78 vs 129.24  ← `/onchain/networks/solana/tokens/GWjiAeknu98qHECNjEej5tZHPxSdp1UBUBuff6Axpump/pools + /onchain/networks/solana/pools/E6G516SEPHVtEMJ3wg6CEc3wQuSgcs49Dws3c1wKeBVQ/ohlcv/hour`

## 401K9 `4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA`: CAUTION
- Deepest pool: 401K9 / SOL on pumpswap (`Bp7BdMt9en4Tp1CLA4tjGcKmZE7dfebm9Jd1nKdfVivi`), liquidity $15,981.67, 100.0% of usable liquidity. Selling only there: 0.51% impact.
- Usable pools 1/9, total liquidity $15,981.67, 24h volume $651,526.21, price dispersion n/a, max drawdown over 8 hourly candles 69.9%.
- Ignored 6 pools paired with tokens outside the trusted list (claimed liquidity $8,386.85); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $163.08, volume $65,152.62. Trim suggested: $0.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 1 vs >= 1  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R2 total usable liquidity (USD): 15981.67 vs 10000  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.00505 vs 0.15  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R4 est. price impact within comfort limit: 0.00505 vs 0.02  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.001 vs 1.0  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - CAUTION R6 daily volatility (hourly log returns x sqrt 24): None vs 0.15  ← `/onchain/networks/solana/pools/Bp7BdMt9en4Tp1CLA4tjGcKmZE7dfebm9Jd1nKdfVivi/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 1.0 vs 0.85  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R8 price dispersion across pools: None vs 0.03  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools`
  - PASS R9 position <= recommended max size (binding cap: liquidity): 40.56 vs 163.08  ← `/onchain/networks/solana/tokens/4yEyTEr63Xmfgpe6NergWTZvXyzxLhDmKHwukheewxKA/pools + /onchain/networks/solana/pools/Bp7BdMt9en4Tp1CLA4tjGcKmZE7dfebm9Jd1nKdfVivi/ohlcv/hour`

## Unpriced tokens (no CoinGecko onchain price)
- `FGr2KH65MEamfmcFQJQX1Zaq5Vjzzutnzc9BEnrQpump` amount 62017.319555: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown

## Assumptions
- Exit depth only counts pools paired with SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL or JUP (extend with TRUSTED_QUOTES).
- Price impact: constant-product (x·y=k) on the token side of each pool (half its USD liquidity); concentrated-liquidity pools may differ. Sells split across pools as one combined pool (ideal router).
- Fee per swap assumed 30.0 bps. VaR = 1.645 × daily vol × value (normal, 1-day, 95%).
- Thresholds: {"max_exit_slippage": 0.02, "trapped_slippage": 0.15, "participation": 0.1, "max_days_to_exit": 1.0, "risk_pct": 0.02, "fee_bps": 30.0, "min_pool_reserve_usd": 1000, "min_total_reserve_usd": 10000, "single_pool_share": 0.85, "max_price_dispersion": 0.03, "max_daily_vol": 0.15, "z_95": 1.645, "extra_trusted_quotes": []}
- 10 CoinGecko API calls, RPC calls: getBalance, getTokenAccountsByOwner, getTokenAccountsByOwner.

_Data provided by CoinGecko API (onchain data via GeckoTerminal). Holdings read from Solana mainnet RPC._  
_Estimates from a constant-product model and public market data. Not financial advice; not a quote._