from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, PlainTextResponse
import hmac, hashlib, time
from app.config import validate_config, WEBHOOK_SECRET
from app.models import init_db
from app.storage import insert_message, list_messages, get_stats
from app.logging_utils import log_request
from app.metrics import *
import uuid

app = FastAPI()

@app.on_event("startup")
def startup():
    validate_config()
    init_db()

@app.middleware("http")
async def middleware(request: Request, call_next):
    start = time.time()
    request_id = str(uuid.uuid4())
    response = await call_next(request)
    latency = int((time.time() - start) * 1000)

    remember = {
        "level": "INFO",
        "request_id": request_id,
        "method": request.method,
        "path": request.url.path,
        "status": response.status_code,
        "latency_ms": latency
    }
    log_request(remember)
    http_requests_total.labels(request.url.path, response.status_code).inc()
    request_latency.observe(latency)
    return response

@app.post("/webhook")
async def webhook(request: Request):
    raw = await request.body()
    signature = request.headers.get("X-Signature")

    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        raw,
        hashlib.sha256
    ).hexdigest()

    if signature != expected:
        webhook_requests_total.labels("invalid_signature").inc()
        raise HTTPException(status_code=401, detail="invalid signature")

    data = await request.json()
    result = insert_message(data)
    webhook_requests_total.labels(result).inc()

    return {"status": "ok"}

@app.get("/messages")
def messages(limit: int = 50, offset: int = 0, from_: str = None, since: str = None, q: str = None):
    rows, total = list_messages(
        {"from": from_, "since": since, "q": q},
        limit,
        offset
    )

    return {
        "data": [dict(row) for row in rows],
        "total": total,
        "limit": limit,
        "offset": offset
    }

@app.get("/stats")
def stats():
    return get_stats()

@app.get("/health/live")
def live():
    return {"status": "live"}

@app.get("/health/ready")
def ready():
    try:
        validate_config()
        return {"status": "ready"}
    except:
        raise HTTPException(status_code=503)

@app.get("/metrics")
def metrics():
    return PlainTextResponse(generate_latest())
