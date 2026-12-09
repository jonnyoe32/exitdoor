# ExitDoor report (wallet)

Wallet `CXznDhkLaeeErYpRWW5GioD6RowJgiinGJ8R3yL7Ci8H` at Solana slot 479224865. Bankroll for sizing: $609.24.
Generated 2026-12-09 15:18 NZDT (2026-12-09T02:18:36Z).

**5 positions, $598.92 analysed. Estimated cost to exit everything now: $44.18. 98.6% of value is CAUTION or TRAPPED.** Verdicts: {'OK': 1, 'CAUTION': 2, 'TRAPPED': 2}. Unpriced tokens: 7.

| Token | Value | Verdict | Exit impact | Exit cost | Time to exit | Daily vol | 1-day VaR95 | Max size (binding cap) |
|---|---|---|---|---|---|---|---|---|
| GTA6 | $557.87 | **CAUTION** | 5.99% | $35.08 | 4.8 h | 16.8% | $153.91 | $44.16 (volatility) |
| SHARKBUX | $12.42 | **CAUTION** | 0.90% | $0.15 | 22.5 d | 8.7% | $1.77 | $0.55 (volume) |
| Bluenami | $11.28 | **TRAPPED** | 1.68% | $0.22 | never (no volume) | n/a | n/a | $0.00 (volume) |
| chan | $8.70 | **TRAPPED** | 100.00% | $8.70 | 22.6 d | n/a | n/a | $0.00 (liquidity) |
| USDC | $8.65 | **OK** | 0.00% | $0.03 | 0.0 h | 1.5% | $0.21 | $495.14 (volatility) |

## GTA6 `4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz`: CAUTION
- Deepest pool: GTA6 / SOL on meteora (`xg71xrhn7MEj5akrZGteuYeiTLbBzyNCpBn69bRYd5a`), liquidity $15,148.72, 86.5% of usable liquidity. Selling only there: 6.86% impact.
- Usable pools 2/20, total liquidity $17,518.56, 24h volume $28,089.97, price dispersion 1.44%, max drawdown over 168 hourly candles 36.6%.
- Ignored 10 pools paired with tokens outside the trusted list (claimed liquidity $159,606.46); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $178.76, volume $2,809.00, volatility $44.16. Trim suggested: $513.71.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 2 vs >= 1  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - PASS R2 total usable liquidity (USD): 17518.56 vs 10000  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.05988 vs 0.15  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - CAUTION R4 est. price impact within comfort limit: 0.05988 vs 0.02  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.199 vs 1.0  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - CAUTION R6 daily volatility (hourly log returns x sqrt 24): 0.16772 vs 0.15  ← `/onchain/networks/solana/pools/xg71xrhn7MEj5akrZGteuYeiTLbBzyNCpBn69bRYd5a/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 0.8647 vs 0.85  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - PASS R8 price dispersion across pools: 0.01437 vs 0.03  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools`
  - CAUTION R9 position <= recommended max size (binding cap: volatility): 557.87 vs 44.16  ← `/onchain/networks/solana/tokens/4kjruqGHDsSqkMdFfCjV7Vb62HPFhtXyWc2t6JpQzDnz/pools + /onchain/networks/solana/pools/xg71xrhn7MEj5akrZGteuYeiTLbBzyNCpBn69bRYd5a/ohlcv/hour`

## SHARKBUX `ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v`: CAUTION
- Deepest pool: SHARKBUX / SOL on pumpswap (`GCApLjm8aviTumEXSYPCVMGK6Rer9KG7gUN4L9YKP394`), liquidity $2,727.74, 100.0% of usable liquidity. Selling only there: 0.90% impact.
- Usable pools 1/5, total liquidity $2,727.74, 24h volume $5.53, price dispersion n/a, max drawdown over 168 hourly candles 28.0%.
- Size caps: liquidity $27.83, volume $0.55, volatility $85.35. Trim suggested: $11.87.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 1 vs >= 1  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - CAUTION R2 total usable liquidity (USD): 2727.74 vs 10000  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.00903 vs 0.15  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - PASS R4 est. price impact within comfort limit: 0.00903 vs 0.02  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - CAUTION R5 days to exit at 10% of 24h volume: 22.468 vs 1.0  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - PASS R6 daily volatility (hourly log returns x sqrt 24): 0.08679 vs 0.15  ← `/onchain/networks/solana/pools/GCApLjm8aviTumEXSYPCVMGK6Rer9KG7gUN4L9YKP394/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 1.0 vs 0.85  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - PASS R8 price dispersion across pools: None vs 0.03  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools`
  - CAUTION R9 position <= recommended max size (binding cap: volume): 12.42 vs 0.55  ← `/onchain/networks/solana/tokens/ttwocSxKgj4NpQEUzBaFzLxEFzVdLytUbLsnnjGew9v/pools + /onchain/networks/solana/pools/GCApLjm8aviTumEXSYPCVMGK6Rer9KG7gUN4L9YKP394/ohlcv/hour`

## Bluenami `FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump`: TRAPPED
- Deepest pool: Bluenami / SOL on pump-fun (`4nEbp1xogBztLerD8nHQideTmLLNvvJBjhG7qqbxJfL6`), liquidity $1,319.20, 100.0% of usable liquidity. Selling only there: 1.68% impact.
- Usable pools 1/1, total liquidity $1,319.20, 24h volume $0.00, price dispersion n/a, max drawdown over 6 hourly candles 8.9%.
- Size caps: liquidity $13.46, volume $0.00. Trim suggested: $11.28.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 1 vs >= 1  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - CAUTION R2 total usable liquidity (USD): 1319.2 vs 10000  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.01681 vs 0.15  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - PASS R4 est. price impact within comfort limit: 0.01681 vs 0.02  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - TRAPPED R5 days to exit at 10% of 24h volume: None vs 1.0  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - CAUTION R6 daily volatility (hourly log returns x sqrt 24): None vs 0.15  ← `/onchain/networks/solana/pools/4nEbp1xogBztLerD8nHQideTmLLNvvJBjhG7qqbxJfL6/ohlcv/hour`
  - CAUTION R7 share of liquidity in the single deepest pool: 1.0 vs 0.85  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - PASS R8 price dispersion across pools: None vs 0.03  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools`
  - CAUTION R9 position <= recommended max size (binding cap: volume): 11.28 vs 0.0  ← `/onchain/networks/solana/tokens/FhZUZusjTmQtXSBR8XX1njGCJpv7dtJ14BFLYy7xpump/pools + /onchain/networks/solana/pools/4nEbp1xogBztLerD8nHQideTmLLNvvJBjhG7qqbxJfL6/ohlcv/hour`

## chan `3HbtcdxLuTWL9cCUW11ukHzy6jKsqigLtrp1sRwfLoat`: TRAPPED
- Usable pools 0/4, total liquidity $0.00, 24h volume $3.85, price dispersion n/a, max drawdown over 0 hourly candles n/a.
- Ignored 2 pools paired with tokens outside the trusted list (claimed liquidity $13,010.70); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $0.00, volume $0.38. Trim suggested: $8.70.
- Decision log:
  - TRAPPED R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 0 vs >= 1  ← `/onchain/networks/solana/tokens/3HbtcdxLuTWL9cCUW11ukHzy6jKsqigLtrp1sRwfLoat/pools`

## USDC `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`: OK
- Deepest pool: PYUSD / USDC on orca (`9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B`), liquidity $15,787,019.79, 38.4% of usable liquidity. Selling only there: 0.00% impact.
- Usable pools 8/37, total liquidity $41,095,038.82, 24h volume $161,961,864.53, price dispersion 0.14%, max drawdown over 168 hourly candles 1.4%.
- Ignored 27 pools paired with tokens outside the trusted list (claimed liquidity $53,396,357,676.13); that liquidity can be faked by pricing a junk token high.
- Size caps: liquidity $419,337.13, volume $16,196,186.45, volatility $495.14. Trim suggested: $0.00.
- Decision log:
  - PASS R1 pools vs SOL/USDC/USDT/LST/JUP with >= $1,000 liquidity: 8 vs >= 1  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R2 total usable liquidity (USD): 41095038.82 vs 10000  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R3 est. price impact to sell whole position across pools: 0.0 vs 0.15  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R4 est. price impact within comfort limit: 0.0 vs 0.02  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R5 days to exit at 10% of 24h volume: 0.0 vs 1.0  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R6 daily volatility (hourly log returns x sqrt 24): 0.01496 vs 0.15  ← `/onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`
  - PASS R7 share of liquidity in the single deepest pool: 0.3842 vs 0.85  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R8 price dispersion across pools: 0.00144 vs 0.03  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools`
  - PASS R9 position <= recommended max size (binding cap: volatility): 8.65 vs 495.14  ← `/onchain/networks/solana/tokens/EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v/pools + /onchain/networks/solana/pools/9tXiuRRw7kbejLhZXtxDxYs2REe43uH2e7k1kocgdM9B/ohlcv/hour`

## Unpriced tokens (no CoinGecko onchain price)
- `HGE5K8mQtD7zYGfTCimkPRQ7HLKuefS26Z58XNxzuWuf` amount 15157.284198: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `594Zy7o8Rn6YBW7XTugXQyYm1wRLj3aUNhEvnFPipump` amount 13417.972926: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `ApSdCqngSXJedojsxSime2BSWBGs3L7KZkA9FMjepump` amount 519641.101175: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `8vMGeFfYgKvcNDmn7e3BdCprMe31sNT8GzKu2bL1pump` amount 14794.71498: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `EXpTAWYjE7TCptimzPcBTcXS5QizjKq2huVof3JPpump` amount 33967.568796: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `BtSvtGREKtTWuc5YMQE1SVHJsGCb5YCyFS8G73sypump` amount 10043404.633114: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown
- `G7kYdpNUWGorD9kaTFLbZPHbS1kqSANgNErSkrUpump` amount 22271.880046: no CoinGecko onchain price: no indexed DEX pool, so treat as unexitable or unknown

## Assumptions
- Exit depth only counts pools paired with SOL, USDC, USDT, PYUSD, JitoSOL, mSOL, JupSOL, bSOL or JUP (extend with TRUSTED_QUOTES).
- Price impact: constant-product (x·y=k) on the token side of each pool (half its USD liquidity); concentrated-liquidity pools may differ. Sells split across pools as one combined pool (ideal router).
- Fee per swap assumed 30.0 bps. VaR = 1.645 × daily vol × value (normal, 1-day, 95%).
- Thresholds: {"max_exit_slippage": 0.02, "trapped_slippage": 0.15, "participation": 0.1, "max_days_to_exit": 1.0, "risk_pct": 0.02, "fee_bps": 30.0, "min_pool_reserve_usd": 1000, "min_total_reserve_usd": 10000, "single_pool_share": 0.85, "max_price_dispersion": 0.03, "max_daily_vol": 0.15, "z_95": 1.645, "extra_trusted_quotes": []}
- 13 CoinGecko API calls, RPC calls: getBalance, getTokenAccountsByOwner, getTokenAccountsByOwner.

_Data provided by CoinGecko API (onchain data via GeckoTerminal). Holdings read from Solana mainnet RPC._  
_Estimates from a constant-product model and public market data. Not financial advice; not a quote._