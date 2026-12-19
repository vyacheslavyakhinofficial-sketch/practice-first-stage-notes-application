import logging
from contextlib import asynccontextmanager
from time import perf_counter

from fastapi import FastAPI, Request, Response

from src.api.routers import router
from src.core.logging import configure_logging
from src.database.session import engine
from src.models.base import Base

configure_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.connect() as conn:
        Base.metadata.create_all(conn)
    yield
    engine.dispose()


app = FastAPI(lifespan=lifespan)

logger = logging.getLogger("app.middleware")


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    started_at = perf_counter()
    try:
        response: Response = await call_next(request)
    except Exception:
        duration_ms = (perf_counter() - started_at) * 1000
        logger.exception(
            "Request failed: %s %s completed_in=%.2fms",
            request.method,
            request.url.path,
            duration_ms,
        )
        raise
    duration_ms = (perf_counter() - started_at) * 1000
    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


app.include_router(router)
