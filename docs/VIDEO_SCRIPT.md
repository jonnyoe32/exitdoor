# ExitDoor demo video script (target 2:45, hard max 3:00)

Record with OBS or Loom: screen plus voice. Before recording, run `pytest -q` and have the web UI open at http://localhost:8000 with your key set. Use your own wallet, or any public wallet you're comfortable showing. Blur nothing secret; there are no secrets on screen. **Never show the .env file.**

| Time | Screen | Say (roughly) |
|---|---|---|
| 0:00–0:20 | The ExitDoor landing page | "On long-tail Solana tokens, the price on the chart isn't what you get. What matters is whether you can get out. ExitDoor answers that for every position in a wallet, using CoinGecko onchain data." |
| 0:20–0:45 | Click **Connect Phantom**, the address fills in, click **Scan wallet**. Status line shows the RPC and CoinGecko calls. | "It reads my holdings straight from Solana mainnet, SOL plus SPL and Token-2022 tokens. Read-only, no signature. Then it prices each one with CoinGecko's Solana onchain endpoints." |
| 0:45–1:15 | KPI cards, then the table | "Here's the headline: estimated cost to exit everything right now, and how much of my wallet is CAUTION or TRAPPED. For each token: exit impact, exit cost in dollars, time to exit at 10% of daily volume, daily volatility, one-day VaR, and the max size I should hold." |
| 1:15–1:50 | Expand a memecoin row | "Click a row and you get the decision log. Every rule, the value, the threshold, and the exact CoinGecko endpoint it came from. This one has a single thin pool. Selling would cost [X]%, and the binding cap is liquidity, so ExitDoor says trim [$Y]." |
| 1:50–2:15 | Expand the SOL row and point at the "Ignored N pools… claimed liquidity" line | "Numbers have to be right. Some pools pair a token with junk that claims billions in liquidity. ExitDoor only counts pools against SOL, USDC, USDT and LSTs, and it shows what it threw out." |
| 2:15–2:35 | Terminal: `python -m exitdoor token <mint> --size-usd 5000 --bankroll 20000` | "Plan mode, before you buy: can this pool take five thousand dollars in and out? Round-trip cost, and which cap limits the size. Every run also lands in a decisions.jsonl log." |
| 2:35–2:50 | README sections: CoinGecko endpoints table, tests passing | "The maths is unit-tested against explicit x·y=k pool maths, every assumption is in the report, and it runs from the README with a free CoinGecko key." |
| 2:50–3:00 | Footer attribution | "ExitDoor. Know the exit before you walk in. Data by CoinGecko API." |

Fill [X]/[Y] from your actual run. Don't read numbers that aren't on screen.
