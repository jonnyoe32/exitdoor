"""Command line: python -m exitdoor wallet <ADDRESS> | token <MINT> --size-usd 500"""
from __future__ import annotations

import argparse
import sys

from .analyzer import Analyzer
from .cg_client import CoinGeckoError
from .config import AppSettings
from .report import save, to_markdown
from .solana_rpc import SolanaError


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="exitdoor", description="Can you actually get out of your Solana positions?")
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("wallet", help="analyse every holding of a Solana wallet (read-only)")
    w.add_argument("address")
    w.add_argument("--bankroll", type=float, default=None, help="USD bankroll for VaR sizing (default: wallet value)")
    t = sub.add_parser("token", help="plan a position: can a pool absorb $SIZE in and out?")
    t.add_argument("mint")
    t.add_argument("--size-usd", type=float, required=True)
    t.add_argument("--bankroll", type=float, default=None)
    for p in (w, t):
        p.add_argument("--no-save", action="store_true")
        p.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    a = ap.parse_args(argv)

    s = AppSettings.from_env()
    try:
        an = Analyzer(s, progress=lambda m: print(f"… {m}", file=sys.stderr))
        rep = an.wallet(a.address, a.bankroll) if a.cmd == "wallet" else an.token(a.mint, a.size_usd, a.bankroll)
    except (CoinGeckoError, SolanaError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.json:
        import json

        print(json.dumps(rep, indent=2, default=str))
    else:
        print(to_markdown(rep))
    if not a.no_save:
        j, m = save(rep, s.reports_dir)
        print(f"\nsaved {j} and {m}; decision log appended to {s.reports_dir}/decisions.jsonl", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
