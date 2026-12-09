#!/usr/bin/env bash
# ExitDoor demo: needs .env with COINGECKO_API_KEY. Read-only; nothing is signed or sent.
set -euo pipefail
cd "$(dirname "$0")/.."
WALLET="${1:-}"
echo "== 1. Plan mode: can a deep token absorb \$5,000 in and out? (JUP, bankroll \$20k)"
python -m exitdoor token JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN --size-usd 5000 --bankroll 20000
echo
echo "== 2. Same question for SOL itself"
python -m exitdoor token So11111111111111111111111111111111111111112 --size-usd 5000 --bankroll 20000
if [ -n "$WALLET" ]; then
  echo
  echo "== 3. Wallet mode: every holding of $WALLET"
  python -m exitdoor wallet "$WALLET"
else
  echo
  echo "(pass a Solana wallet address as the first argument to run wallet mode too)"
fi
echo
echo "Reports and decisions.jsonl are in ./reports"
