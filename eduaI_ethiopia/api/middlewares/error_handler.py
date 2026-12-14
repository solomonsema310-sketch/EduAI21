import logging
import traceback
import uuid
from datetime import datetime, timezone
from typing import Any, Optional
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, OperationalError


logger = logging.getLogger(__name__)


def _build_error_response(
    error_type: str,
    message: str,
    status_code: int,
    details: Any = None,
    path: Optional[str] = None,
    code: Optional[str] = None,
) -> JSONResponse:
    error_obj: dict[str, Any] = {
        "type": error_type,
        "message": message,
        "status_code": status_code,
    }
    if code:
        error_obj["code"] = code
    body: dict[str, Any] = {
        "success": False,
        "error": error_obj,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "request_id": str(uuid.uuid4()),
    }
    if details is not None:
        body["error"]["details"] = details
    if path:
        body["error"]["path"] = path
    return JSONResponse(status_code=status_code, content=body)


async def custom_http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    error_type_map = {
        400: "bad_request",
        401: "unauthorized",
        403: "forbidden",
        404: "not_found",
        405: "method_not_allowed",
        408: "request_timeout",
        409: "conflict",
        413: "payload_too_large",
        415: "unsupported_media_type",
        422: "validation_error",
        429: "too_many_requests",
        500: "internal_server_error",
        501: "not_implemented",
        502: "bad_gateway",
        503: "service_unavailable",
        504: "gateway_timeout",
    }
    error_type = error_type_map.get(exc.status_code, f"http_{exc.status_code}")
    message = exc.detail if isinstance(exc.detail, str) else str(exc.detail)
    code = None
    if exc.status_code == 404 and message == "Not Found":
        message = f"Resource not found: {request.method} {request.url.path}"
    if exc.status_code == 401 and message == "Not authenticated":
        message = "Authentication required. Please login to access this resource."
        code = "auth_required"
    if exc.status_code == 403:
        message = message or "You do not have permission to perform this action."
        code = "forbidden"
    if exc.status_code == 422 and "email" in message.lower():
        code = "invalid_email"
    return _build_error_response(
        error_type=error_type,
        message=message,
        status_code=exc.status_code,
        details=exc.detail if isinstance(exc.detail, (dict, list)) else None,
        path=request.url.path,
        code=code,
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    errors = []
    for err in exc.errors():
        loc = err.get("loc", [])
        field = ".".join(str(p) for p in loc[1:]) if len(loc) > 1 else (loc[0] if loc else "")
        msg = err.get("msg", "Invalid value")
        err_type = err.get("type", "invalid")
        formatted = {"field": field, "message": msg, "type": err_type}
        if "input" in err:
            formatted["input"] = err["input"]
        if "ctx" in err:
            formatted["ctx"] = err["ctx"]
        errors.append(formatted)
    message = f"{len(errors)} validation error(s) found. "
    code = None
    if errors:
        first = errors[0]
        message += f"Field '{first['field']}': {first['message']}"
        if first.get("field") in {"email", "Email"}:
            code = "invalid_email"
    logger.warning(f"Validation error at {request.url.path}: {errors}")
    return _build_error_response(
        error_type="validation_error",
        message=message,
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        details=errors,
        path=request.url.path,
        code=code,
    )


async def sqlalchemy_integrity_error_handler(
    request: Request, exc: IntegrityError
) -> JSONResponse:
    original_msg = str(exc.orig) if exc.orig else str(exc)
    detail = "Database constraint violation. A duplicate or invalid value was provided."
    if "UNIQUE" in original_msg.upper() or "unique" in original_msg:
        if "email" in original_msg.lower():
            detail = "An account with this email already exists."
        elif "username" in original_msg.lower():
            detail = "This username is already taken."
        else:
            detail = "A duplicate record already exists."
    elif "FOREIGN" in original_msg.upper() or "foreign" in original_msg:
        detail = "Referenced record does not exist."
    elif "NOT NULL" in original_msg.upper():
        detail = "Required field is missing."
    logger.error(
        f"IntegrityError at {request.url.path}: {original_msg}\n"
        f"{traceback.format_exc()}"
    )
    return _build_error_response(
        error_type="database_constraint_error",
        message=detail,
        status_code=status.HTTP_409_CONFLICT,
        path=request.url.path,
    )


async def sqlalchemy_operational_error_handler(
    request: Request, exc: OperationalError
) -> JSONResponse:
    logger.error(
        f"OperationalError at {request.url.path}: {exc}\n"
        f"{traceback.format_exc()}"
    )
    return _build_error_response(
        error_type="database_connection_error",
        message="Database service is currently unavailable. Please try again in a moment.",
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        path=request.url.path,
    )


async def sqlalchemy_generic_error_handler(
    request: Request, exc: SQLAlchemyError
) -> JSONResponse:
    logger.error(
        f"SQLAlchemyError at {request.url.path}: {exc}\n"
        f"{traceback.format_exc()}"
    )
    return _build_error_response(
        error_type="database_error",
        message="An unexpected database error occurred. Please try again.",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        path=request.url.path,
    )


async def generic_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    logger.error(
        f"Unhandled exception at {request.method} {request.url.path}: {exc}\n"
        f"{traceback.format_exc()}"
    )
    message = "An unexpected error occurred while processing your request."
    try:
        from config.settings import settings
        if settings.ENVIRONMENT == "development":
            message = f"{type(exc).__name__}: {exc}"
    except Exception:
        pass
    return _build_error_response(
        error_type="internal_server_error",
        message=message,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        path=request.url.path,
    )


async def value_error_handler(
    request: Request, exc: ValueError
) -> JSONResponse:
    logger.warning(f"ValueError at {request.url.path}: {exc}")
    return _build_error_response(
        error_type="invalid_input",
        message=str(exc) or "Invalid input value provided.",
        status_code=status.HTTP_400_BAD_REQUEST,
        path=request.url.path,
    )


def register_error_handlers(app) -> None:
    app.add_exception_handler(StarletteHTTPException, custom_http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(IntegrityError, sqlalchemy_integrity_error_handler)
    app.add_exception_handler(OperationalError, sqlalchemy_operational_error_handler)
    app.add_exception_handler(SQLAlchemyError, sqlalchemy_generic_error_handler)
    app.add_exception_handler(ValueError, value_error_handler)
    app.add_exception_handler(Exception, generic_exception_handler)
