# Trusted pairing-token mints: verification (9 Dec 2026, NZDT)

ExitDoor only counts a pool as exit depth if the OTHER side of the pool is one of these mints (`TRUSTED_QUOTES` in `exitdoor/analyzer.py`). Each was checked against the issuer's or project's official documentation, plus CoinGecko's own onchain token endpoint (`/onchain/networks/solana/tokens/{mint}`, which returned the expected symbol and name for all nine).

| Token | Mint in code | Official source checked | Result |
|---|---|---|---|
| Wrapped SOL | `So11111111111111111111111111111111111111112` | Solana Program Library `native_mint` (github.com/solana-labs/solana-program-library, token/program/src/native_mint.rs) | ✅ matches |
| USDC | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` | Circle: developers.circle.com/stablecoins/usdc-contract-addresses (Solana) | ✅ matches |
| USDT | `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB` | Tether: tether.to/en/supported-protocols (Solana) | ✅ matches |
| PYUSD | `2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo` | Paxos: docs.paxos.com/guides/stablecoin/pyusd/mainnet; PayPal help article; solana.com/pyusd | ✅ matches |
| JitoSOL | `J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn` | Jito Foundation: jito.network/docs/jitosol/.../deployed-programs and technical FAQs | ✅ matches |
| mSOL | `mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So` | Marinade: docs.marinade.finance/developers/contract-addresses | ✅ matches |
| JupSOL | `jupSoLaHXQiZZTSfEWMTRRgpnyFm8f6sZdosWBjx93v` | Jupiter: docs.jup.ag/user-docs/earn/stake-sol/jupsol | ✅ matches |
| bSOL | `bSo13r4TkiE4KumL71LsHTPpL2euBYLFx6h9HP3piy1` | BlazeStake: stake-docs.solblaze.org/developers/addresses | ✅ matches |
| JUP | `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | Jupiter: docs.jup.ag/user-docs/more/jup-token | ✅ matches |

No addresses needed changing. Also cross-checked: the archived Solana token list (github.com/solana-labs/token-list) lists SOL, USDC, USDT, mSOL and bSOL with these addresses; Jupiter's token API marks JitoSOL, JupSOL, PYUSD and JUP as verified.
