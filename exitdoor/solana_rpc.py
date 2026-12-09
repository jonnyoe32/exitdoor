"""Read a wallet's holdings straight from Solana mainnet (JSON-RPC, read-only)."""
from __future__ import annotations

from dataclasses import dataclass

import time

import httpx

TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
TOKEN_2022_PROGRAM = "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
WSOL_MINT = "So11111111111111111111111111111111111111112"
LAMPORTS = 1_000_000_000
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


class SolanaError(RuntimeError):
    pass


def b58decode(s: str) -> bytes:
    n = 0
    for ch in s:
        i = _B58.find(ch)
        if i < 0:
            raise ValueError(f"invalid base58 character {ch!r}")
        n = n * 58 + i
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    pad = len(s) - len(s.lstrip("1"))
    return b"\x00" * pad + raw


def is_pubkey(s: str) -> bool:
    try:
        return 32 <= len(s) <= 44 and len(b58decode(s)) == 32
    except ValueError:
        return False


@dataclass
class Holding:
    mint: str
    amount: float
    decimals: int
    program: str  # "native", "spl-token" or "token-2022"
    accounts: int = 1


class SolanaRPC:
    def __init__(self, url: str, timeout: float = 20.0, transport: httpx.BaseTransport | None = None):
        self.url = url
        self._http = httpx.Client(timeout=timeout, transport=transport)
        self._id = 0
        self.calls: list[str] = []

    def _rpc(self, method: str, params: list) -> dict:
        self._id += 1
        self.calls.append(method)
        for attempt in range(5):  # public RPC endpoints rate-limit (HTTP 429): back off and retry
            try:
                r = self._http.post(self.url, json={"jsonrpc": "2.0", "id": self._id, "method": method, "params": params})
            except httpx.TransportError:
                if attempt == 4:
                    raise
                time.sleep(2 ** attempt)
                continue
            if r.status_code == 429 or r.status_code >= 500:
                if attempt == 4:
                    break
                time.sleep(_retry_after(r) or min(2 ** attempt, 8))
                continue
            break
        if r.status_code != 200:
            raise SolanaError(f"Solana RPC {method} -> HTTP {r.status_code}: {r.text[:200]}")
        body = r.json()
        if "error" in body:
            raise SolanaError(f"Solana RPC {method} error: {body['error']}")
        return body["result"]

    def holdings(self, owner: str) -> tuple[list[Holding], int]:
        """SOL (as wrapped-SOL mint, for pricing) + every SPL / Token-2022 balance > 0. Returns (holdings, slot)."""
        if not is_pubkey(owner):
            raise SolanaError(f"Not a valid Solana address: {owner!r}")
        bal = self._rpc("getBalance", [owner, {"commitment": "confirmed"}])
        slot = int(bal.get("context", {}).get("slot", 0))
        by_mint: dict[str, Holding] = {}
        lamports = int(bal.get("value", 0))
        if lamports:
            by_mint[WSOL_MINT] = Holding(WSOL_MINT, lamports / LAMPORTS, 9, "native")
        for program, label in ((TOKEN_PROGRAM, "spl-token"), (TOKEN_2022_PROGRAM, "token-2022")):
            res = self._rpc(
                "getTokenAccountsByOwner",
                [owner, {"programId": program}, {"encoding": "jsonParsed", "commitment": "confirmed"}],
            )
            for h in parse_token_accounts(res, label):
                if h.mint in by_mint:
                    by_mint[h.mint].amount += h.amount
                    by_mint[h.mint].accounts += 1
                else:
                    by_mint[h.mint] = h
        return [h for h in by_mint.values() if h.amount > 0], slot

    def close(self) -> None:
        self._http.close()


def parse_token_accounts(result: dict, label: str) -> list[Holding]:
    out = []
    for acc in result.get("value", []):
        info = acc["account"]["data"]["parsed"]["info"]
        ta = info["tokenAmount"]
        amt = float(ta.get("uiAmountString") or ta.get("uiAmount") or 0)
        if amt > 0:
            out.append(Holding(info["mint"], amt, int(ta.get("decimals", 0)), label))
    return out


def _retry_after(r: httpx.Response) -> float | None:
    try:
        return min(float(r.headers.get("retry-after", "")), 30.0)
    except ValueError:
        return None
