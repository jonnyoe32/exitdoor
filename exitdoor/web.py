"""Minimal web UI. The CoinGecko key stays on the server; the browser only sees results.

Run: uvicorn exitdoor.web:app --port 8000
"""
from __future__ import annotations

import os
import threading

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from .analyzer import Analyzer
from .cg_client import CoinGeckoError
from .config import AppSettings
from .report import save
from .solana_rpc import SolanaError

app = FastAPI(title="ExitDoor", version="0.1.0")
_static = os.path.join(os.path.dirname(__file__), "static")
_lock = threading.Lock()
_an: Analyzer | None = None


def analyzer() -> Analyzer:
    global _an
    if _an is None:
        _an = Analyzer(AppSettings.from_env())
    _an.cg.calls.clear()
    _an.rpc.calls.clear()
    return _an


@app.get("/")
def index():
    return FileResponse(os.path.join(_static, "index.html"))


@app.get("/api/health")
def health():
    s = AppSettings.from_env()
    return {"ok": True, "coingecko_key_configured": bool(s.coingecko_api_key), "plan": s.coingecko_plan}


def _run(fn):
    with _lock:  # one analysis at a time keeps us inside the API rate limit
        try:
            rep = fn(analyzer())
        except (CoinGeckoError, SolanaError, ValueError) as e:
            raise HTTPException(400, str(e))
    save(rep, AppSettings.from_env().reports_dir)
    return rep


@app.get("/api/wallet/{address}")
def wallet(address: str, bankroll: float | None = Query(None, gt=0)):
    return _run(lambda a: a.wallet(address, bankroll))


@app.get("/api/token/{mint}")
def token(mint: str, size_usd: float = Query(..., gt=0), bankroll: float | None = Query(None, gt=0)):
    return _run(lambda a: a.token(mint, size_usd, bankroll))
