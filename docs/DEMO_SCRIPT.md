# Demo walkthrough (for judges or a live call)

1. `cp .env.example .env` and add a CoinGecko key (free Demo key, or Pro with `COINGECKO_PLAN=pro`).
2. `pip install -r requirements.txt && pytest -q`. 27 offline tests should pass.
3. `scripts/demo.sh [wallet]`:
   - JUP, $5k plan with a $20k bankroll: shows exit and entry impact, round-trip cost, caps and the binding cap.
   - SOL, the same plan: shows the fake-liquidity filter ("Ignored N pools…").
   - Wallet mode, if you pass an address: every holding, unpriced tokens, and the decision log.
4. `uvicorn exitdoor.web:app --port 8000`, then open the page, connect Phantom or paste an address, and click a row for its decision log.
5. Open `reports/decisions.jsonl` to see the persistent log.
