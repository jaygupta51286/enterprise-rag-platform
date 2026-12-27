"""Atlas API composition root."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.v1.router import router
from src.core.config import settings
from src.observability.request_context import RequestContextMiddleware
from src.observability.metrics import metrics_response
from src.persistence.database import database_ready
from uuid import UUID

COLLECTIONS = {UUID("00000000-0000-0000-0000-000000000001")}

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    docs_url="/api/docs" if settings.docs_enabled else None,
    redoc_url=None,
)
app.add_middleware(RequestContextMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-User-Collections"],
)
app.include_router(router, prefix=settings.api_prefix)


@app.get("/health/live", tags=["system"])
def liveness():
    return {"status": "ok", "service": settings.app_name, "version": settings.version}


@app.get("/health", tags=["system"])
def health_compat():
    return liveness()


@app.get("/metrics", include_in_schema=False)
def metrics():
    return metrics_response()


@app.get("/health/ready", tags=["system"])
def readiness():
    database = database_ready()
    return {
        "status": "ok" if database else "degraded",
        "checks": {"api": "ok", "database": "ok" if database else "unavailable"},
    }
