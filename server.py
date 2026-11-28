"""FUTURES SIGNAL backend starter. Requires verified VNDirect feed entitlement/current symbols."""
import asyncio, json, os, time
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Any

import websockets
from dotenv import load_dotenv
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()
WS_URL = os.getenv("VNDIRECT_WS_URL", "wss://price-cmc-04.vndirect.com.vn/realtime/websocket")
DERIVATIVE_SYMBOL = os.getenv("VNDIRECT_DERIVATIVE_SYMBOL", "").strip()
INDEX_CODES = [x.strip() for x in os.getenv("VNDIRECT_INDEX_CODES", "10,11,12,13,02,03").split(",") if x.strip()]
latest: dict[str, Any] = {"connected": False, "mode": "not_configured", "updated_at": None, "data": {}}
clients: set[WebSocket] = set()


def num(x, scale=1):
    try: return float(x) * scale
    except (ValueError, TypeError): return None


def parse_message(raw: str):
    obj = json.loads(raw)
    typ, data = obj.get("type"), obj.get("data")
    if not isinstance(data, str): return None
    a = data.split("|")
    if typ == "DERIVATIVE_OPT" and len(a) >= 59:
        # Field positions follow the public VNDIRECT sample parser; prices are scaled x1,000 there.
        return {"kind":"derivative", "symbol":a[11], "last":num(a[12],1000), "match":num(a[17],1000),
                "volume":num(a[1]), "oi":num(a[25]), "open":num(a[26],1000), "high":num(a[14],1000),
                "low":num(a[16],1000), "bid":num(a[3],1000), "bid_qty":num(a[6]),
                "ask":num(a[19],1000), "ask_qty":num(a[22]), "time":a[57], "source_type":typ}
    if typ == "MI" and len(a) >= 19:
        return {"kind":"index", "market_id":a[0], "advance":num(a[4]), "decline":num(a[5]),
                "unchanged":num(a[6]), "index":num(a[7]), "change":num(a[8]),
                "trading_time":a[9], "trading_date":a[10], "source_type":typ}
    if typ == "BA" and len(a) >= 20:
        return {"kind":"bidask", "symbol":a[1], "bid":num(a[2]), "bid_qty":num(a[3]),
                "ask":num(a[8]), "ask_qty":num(a[9]), "last":num(a[15]), "volume":num(a[14]), "source_type":typ}
    if typ == "SP" and len(a) >= 23:
        return {"kind":"trade", "symbol":a[3], "last":num(a[11]), "volume":num(a[12]),
                "time":a[2], "source_type":typ}
    return None


async def broadcast(payload):
    stale=[]
    for ws in list(clients):
        try: await ws.send_json(payload)
        except Exception: stale.append(ws)
    for ws in stale: clients.discard(ws)


async def vndirect_loop():
    if not DERIVATIVE_SYMBOL:
        latest.update(connected=False, mode="needs_current_contract", error="Set VNDIRECT_DERIVATIVE_SYMBOL after confirming the active contract with VNDirect.")
        return
    while True:
        try:
            async with websockets.connect(WS_URL, ping_interval=20, ping_timeout=20, close_timeout=5) as ws:
                latest.update(connected=True, mode="feed_connected", error=None)
                # Subscription envelope follows the public VNDIRECT sample. Confirm message names/symbols with VNDirect.
                async def sub(name, codes):
                    await ws.send(json.dumps({"type":"registConsumer","data":{"sequence":0,"params":{"name":name,"codes":codes}}}))
                await sub("DERIVATIVE_OPT", [DERIVATIVE_SYMBOL])
                await sub("MI", INDEX_CODES)
                await broadcast({"event":"connection","connected":True,"at":datetime.now(timezone.utc).isoformat()})
                while True:
                    raw = await asyncio.wait_for(ws.recv(), timeout=35)
                    parsed = parse_message(raw)
                    if parsed:
                        parsed["received_at"] = datetime.now(timezone.utc).isoformat()
                        latest["data"][parsed["kind"] + (":" + str(parsed.get("symbol")) if parsed.get("symbol") else "")] = parsed
                        latest.update(updated_at=parsed["received_at"], connected=True, mode="feed_connected")
                        await broadcast({"event":"market_data","payload":parsed})
        except asyncio.CancelledError:
            raise
        except Exception as e:
            latest.update(connected=False, mode="feed_disconnected", error=str(e), updated_at=datetime.now(timezone.utc).isoformat())
            await broadcast({"event":"connection","connected":False,"error":str(e)[:200]})
            await asyncio.sleep(5)


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(vndirect_loop())
    yield
    task.cancel()
    try: await task
    except asyncio.CancelledError: pass

app = FastAPI(title="FUTURES SIGNAL API", version="0.1.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
async def health():
    return {k:v for k,v in latest.items() if k != "data"}

@app.get("/api/latest")
async def get_latest():
    return latest

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept(); clients.add(ws)
    await ws.send_json({"event":"snapshot","payload":latest})
    try:
        while True: await ws.receive_text()
    except WebSocketDisconnect:
        clients.discard(ws)
