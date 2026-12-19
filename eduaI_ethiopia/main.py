from __future__ import annotations

import os
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

_BACKEND_DIR = str(Path(__file__).resolve().parent)
if _BACKEND_DIR not in sys.path:
    sys.path.insert(0, _BACKEND_DIR)

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from api.middlewares.error_handler import register_error_handlers
from api.routes.ai_routes import router as ai_router
from api.routes.auth_routes import router as auth_router
from api.routes.course_routes import router as course_router
from api.routes.exam_routes import router as exam_router
from api.routes.portal_routes import router as portal_router
from api.routes.user_routes import router as user_router
from config.settings import settings
from database.connection import engine, init_db
from logging_setup import check_db_connection, setup_logging

logger = setup_logging()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    is_serverless = bool(
        os.environ.get("VERCEL")
        or os.environ.get("VERCEL_ENV")
        or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
    )
    try:
        init_db(engine)
    except Exception as exc:
        if not is_serverless:
            raise
        logger.exception("Serverless startup database initialization failed: %s", exc)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,
)

register_error_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=r"^(https?|exp)://(localhost|127\.0\.0\.1|192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+)(:\d+)?$|^https://[a-zA-Z0-9-]+\.vercel\.app$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def request_logging_middleware(request: Request, call_next):
    started = time.perf_counter()
    response = await call_next(request)
    elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        elapsed_ms,
    )
    return response


@app.get("/", response_model=None)
def root(request: Request) -> FileResponse | JSONResponse:
    if _should_serve_web_ui(request):
        return FileResponse(_WEB_INDEX_HTML)
    return JSONResponse(
        {
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "environment": settings.ENVIRONMENT,
            "documentation": {
                "swagger": app.docs_url or "/docs",
                "openapi": app.openapi_url or "",
            },
        }
    )


@app.get("/health")
def health() -> dict[str, Any]:
    ok, _ = check_db_connection(engine)
    return {"status": "healthy", "database": "ok" if ok else "error"}


def _api_overview() -> dict[str, Any]:
    """Return service status and available API entrypoints for /api and /api/v1 root checks."""
    ok, db_msg = check_db_connection(engine)
    return {
        "success": ok,
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "healthy" if ok else "degraded",
        "database": db_msg,
        "endpoints": {
            "portal_api": "/api",
            "mobile_api_v1": settings.API_V1_STR,
            "health": "/api/health",
            "subjects": "/api/subjects",
            "docs": app.docs_url or "/docs",
        },
    }


@app.get("/api", include_in_schema=False)
@app.get("/api/", include_in_schema=False)
@app.get(settings.API_V1_STR)
@app.get(f"{settings.API_V1_STR}/", include_in_schema=False)
def api_root() -> dict[str, Any]:
    return _api_overview()


@app.get(f"{settings.API_V1_STR}/health")
def api_v1_health() -> dict[str, Any]:
    return health()


@app.get(f"{settings.API_V1_STR}/constants")
def constants() -> dict[str, Any]:
    from utils import constants as app_constants

    return {
        "success": True,
        "data": {
            "roles": {
                "user": app_constants.ALL_USER_ROLES,
                "admin": app_constants.ALL_ADMIN_ROLES,
                "all": app_constants.ALL_ROLES,
            },
            "currencies": sorted(app_constants.SUPPORTED_CURRENCIES),
            "languages": app_constants.LANGUAGES,
            "grade_levels": app_constants.GRADE_LEVELS,
            "regions": app_constants.REGIONS_ETHIOPIA,
            "question_types": sorted(app_constants.QUESTION_TYPES),
        },
    }


app.include_router(portal_router, prefix="/api")
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(ai_router, prefix=settings.API_V1_STR)
app.include_router(course_router, prefix=settings.API_V1_STR)
app.include_router(exam_router, prefix=settings.API_V1_STR)
app.include_router(user_router, prefix=settings.API_V1_STR)

_BACKEND_ROOT = Path(__file__).resolve().parent
_WEB_DIST_CANDIDATES = (
    _BACKEND_ROOT.parent / "MyFirstApp" / "dist",
    _BACKEND_ROOT / "web_dist",
)
_WEB_DIST_DIR = next(
    (candidate for candidate in _WEB_DIST_CANDIDATES if (candidate / "index.html").is_file()),
    _WEB_DIST_CANDIDATES[0],
)
_WEB_INDEX_HTML = _WEB_DIST_DIR / "index.html"
_RESERVED_PREFIXES = ("api", "docs", "redoc", "health", "openapi.json", "_expo", "assets")


def _should_serve_web_ui(request: Request) -> bool:
    accept = request.headers.get("accept", "").lower()
    return "text/html" in accept and _WEB_INDEX_HTML.is_file()


for _static_dir in ("_expo", "assets"):
    _mount_path = _WEB_DIST_DIR / _static_dir
    if _mount_path.is_dir():
        app.mount(
            f"/{_static_dir}",
            StaticFiles(directory=str(_mount_path)),
            name=f"web_{_static_dir}",
        )


@app.get("/favicon.ico", include_in_schema=False)
def web_favicon() -> FileResponse:
    favicon = _WEB_DIST_DIR / "favicon.ico"
    if favicon.is_file():
        return FileResponse(favicon)
    raise HTTPException(status_code=404, detail="Not Found")


@app.get("/{full_path:path}", include_in_schema=False)
def web_spa_fallback(full_path: str, request: Request) -> FileResponse:
    normalized = full_path.lstrip("/")
    first_segment = normalized.split("/", 1)[0]
    if first_segment in _RESERVED_PREFIXES or not _should_serve_web_ui(request):
        raise HTTPException(status_code=404, detail="Not Found")
    return FileResponse(_WEB_INDEX_HTML)
