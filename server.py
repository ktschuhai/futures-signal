"""FUTURES SIGNAL 1.2 - local DNSE Production market-data bridge.
Market-data only: no order endpoints or trading-token flow are implemented.
Uses DNSE's published Python WebSocket Market Data SDK (trading_websocket).
"""
from __future__ import annotations
import asyncio, json, os, time, logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("futures-signal")

API_KEY = os.getenv("DNSE_API_KEY", "").strip()
API_SECRET = os.getenv("DNSE_API_SECRET", "").strip()
WS_URL = os.getenv("DNSE_WS_URL", "wss://ws-openapi.dnse.com.vn").strip()
ENCODING = os.getenv("DNSE_ENCODING", "json").strip().lower()
RESOLUTION = os.getenv("DNSE_OHLC_RESOLUTION", "1").strip()

app = FastAPI(title="FUTURES SIGNAL DNSE LIVE", version="1.2.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:8765", "http://localhost:8765"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])

state: dict[str, Any] = {
    "provider": "DNSE", "environment": "PRODUCTION", "connected": False,
    "sdk_loaded": False, "last_message_at": None, "last_error": None,
    "streams": {}, "latest": {"indices": {}, "derivatives": {}, "stocks": {}},
    "message_count": 0, "started_at": None,
}
client = None
runner_task: asyncio.Task | None = None
stop_event = asyncio.Event()


def safe_obj(obj: Any) -> dict:
    if hasattr(obj, "model_dump"):
        return obj.model_dump(mode="json", exclude_none=True)
    if hasattr(obj, "dict"):
        return obj.dict(exclude_none=True)
    if isinstance(obj, dict):
        return obj
    if hasattr(obj, "__dict__"):
        return {k: v for k, v in vars(obj).items() if not k.startswith("_")}
    return {"value": str(obj)}


def on_data(group: str, key: str):
    def _callback(data):
        item = safe_obj(data)
        state["latest"].setdefault(group, {})[key] = item
        state["last_message_at"] = datetime.now(timezone.utc).isoformat()
        state["message_count"] += 1
    return _callback


async def _connect_once():
    global client
    try:
        # DNSE official Market Data SDK module documented at developers.dnse.com.vn/docs/sdk/market_data/
        from trading_websocket import TradingClient
    except Exception as exc:
        state["sdk_loaded"] = False
        state["last_error"] = "Chưa cài DNSE Market Data WebSocket SDK (trading_websocket). Xem HUONG_DAN_CAI_DAT.md. Chi tiết: " + str(exc)
        log.exception("Cannot import DNSE market-data SDK")
        return
    state["sdk_loaded"] = True
    if not API_KEY or not API_SECRET or "PASTE_" in API_KEY or "PASTE_" in API_SECRET:
        state["last_error"] = "Chưa cấu hình API Key/Secret Production trong file .env"
        return
    client = TradingClient(api_key=API_KEY, api_secret=API_SECRET, base_url=WS_URL, encoding=ENCODING)
    state["started_at"] = datetime.now(timezone.utc).isoformat()
    await client.connect()
    state["connected"] = True
    state["last_error"] = None
    state["streams"] = {"market_index": [], "ohlc": []}
    # Indices: DNSE documents VN30 and VNINDEX as market_index names.
    if os.getenv("DNSE_ENABLE_MARKET_INDEX", "true").lower() == "true":
        for idx in ("VN30", "VNINDEX"):
            await client.subscribe_market_index(market_index=idx, on_market_index=on_data("indices", idx), encoding=ENCODING)
            state["streams"]["market_index"].append(idx)
    # DNSE explicitly documents symbolType=VN30F1M for derivatives OHLC subscriptions.
    if os.getenv("DNSE_ENABLE_DERIVATIVE_OHLC", "true").lower() == "true":
        await client.subscribe_ohlc(symbols=["VN30F1M"], resolution=RESOLUTION,
                                    on_bar=on_data("derivatives", "VN30F1M"), encoding=ENCODING)
        state["streams"]["ohlc"].append("VN30F1M:" + RESOLUTION)
    log.info("DNSE WebSocket connected; subscriptions requested: %s", state["streams"])


async def connection_loop():
    while not stop_event.is_set():
        try:
            state["connected"] = False
            await _connect_once()
            if client is None or not state["connected"]:
                await asyncio.sleep(10)
                continue
            # SDK manages its websocket receive loop and ping/pong. Reconnect on task exit.
            while not stop_event.is_set() and state["connected"]:
                await asyncio.sleep(2)
                # Mark stale after 10 minutes only as a warning; quiet market channels may not emit constantly.
                if state["last_message_at"]:
                    age = time.time() - datetime.fromisoformat(state["last_message_at"].replace("Z", "+00:00")).timestamp()
                    state["last_message_age_seconds"] = int(age)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            state["connected"] = False
            state["last_error"] = f"DNSE connection error: {type(exc).__name__}: {exc}"
            log.exception("DNSE connection failed")
            await asyncio.sleep(10)


@app.on_event("startup")
async def startup():
    global runner_task
    stop_event.clear()
    runner_task = asyncio.create_task(connection_loop())

@app.on_event("shutdown")
async def shutdown():
    stop_event.set()
    if runner_task:
        runner_task.cancel()
        try: await runner_task
        except asyncio.CancelledError: pass
    if client is not None and hasattr(client, "disconnect"):
        try: await client.disconnect()
        except Exception: log.exception("WebSocket disconnect failed")

@app.get("/api/health")
async def health():
    # Never return credentials or SDK objects.
    return {k: v for k, v in state.items() if k != "latest"} | {"latest_symbols": {g: list(v.keys()) for g, v in state["latest"].items()}}

@app.get("/api/latest")
async def latest():
    return {"provider": "DNSE", "environment": "PRODUCTION", "connected": state["connected"], "last_message_at": state["last_message_at"], "data": state["latest"]}

@app.get("/api/status")
async def status():
    return await health()

# Serve the PWA from the same local origin so the browser does not need a public API secret.
@app.get("/")
async def home():
    return FileResponse(ROOT / "index.html")

app.mount("/icons", StaticFiles(directory=ROOT / "icons"), name="icons")
