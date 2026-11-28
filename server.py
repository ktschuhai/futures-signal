"""FUTURES SIGNAL 0.9 backend placeholder.

SSI FastConnect connector is intentionally disabled until SSI confirms
Market Data entitlement, WebSocket subscription format, contract symbols,
and credentials. Do not put API secrets in the public GitHub Pages frontend.
"""
from fastapi import FastAPI

app = FastAPI(title="FUTURES SIGNAL API", version="0.9.0")

@app.get("/api/health")
async def health():
    return {
        "connected": False,
        "provider": "SSI FastConnect V3",
        "mode": "pending_provider_approval",
        "message": "SSI Market Data access has not yet been confirmed; no live feed is connected.",
        "updated_at": None,
    }

@app.get("/api/latest")
async def latest():
    return {
        "connected": False,
        "provider": "SSI FastConnect V3",
        "mode": "pending_provider_approval",
        "data": {},
    }
