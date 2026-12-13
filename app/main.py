import logging
import os
import time
from fastapi import FastAPI, Request

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("payment-api")

app = FastAPI()
VERSION = os.getenv("APP_VERSION", "v1")


@app.get("/health/live")
def health_live():
    return {"status": "alive", "version": VERSION}


@app.get("/health/ready")
def health_ready():
    return {"status": "ready", "version": VERSION}


@app.api_route("/{full_path:path}", methods=["GET", "POST"])
async def handle_request(full_path: str, request: Request):
    start = time.perf_counter()
    body = await request.body()
    elapsed_ms = round((time.perf_counter() - start) * 1000, 2)

    logger.info(
        "version=%s method=%s path=/%s x_canary=%s body_len=%d latency_ms=%s",
        VERSION,
        request.method,
        full_path,
        request.headers.get("x-canary"),
        len(body),
        elapsed_ms,
    )
    return {
        "served_by": VERSION,
        "path": f"/{full_path}",
        "x_canary_header": request.headers.get("x-canary"),
    }
