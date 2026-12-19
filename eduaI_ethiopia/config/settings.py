import os
import tempfile
from typing import List, Optional


_BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ROOT_DIR: str = os.path.dirname(_BASE_DIR)
_IS_VERCEL: bool = bool(
    os.environ.get("VERCEL")
    or os.environ.get("VERCEL_ENV")
    or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
)
_DEFAULT_UPLOADS: str = os.path.join(tempfile.gettempdir(), "eduai_uploads")


def _load_env_file(env_path: str) -> None:
    """Load simple KEY=VALUE pairs from a .env file without overriding existing OS env vars."""
    if not os.path.isfile(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("export "):
                    line = line[7:].strip()
                if "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()
                if not key:
                    continue
                if (len(value) >= 2) and (
                    (value[0] == '"' and value[-1] == '"')
                    or (value[0] == "'" and value[-1] == "'")
                ):
                    value = value[1:-1]
                os.environ.setdefault(key, value)
    except OSError:
        pass


if not _IS_VERCEL:
    _load_env_file(os.path.join(_BASE_DIR, ".env"))
    _load_env_file(os.path.join(_ROOT_DIR, ".env"))


def normalize_database_url(raw_url: Optional[str]) -> str:
    """Normalize DATABASE_URL for SQLAlchemy (defaulting to sqlite:///./eduai.db)."""
    url = (raw_url or "").strip() or "sqlite:///./eduai.db"
    if url.startswith("postgres://"):
        url = "postgresql://" + url[len("postgres://") :]
    return url


class Settings:
    APP_NAME: str = "EduAI Ethiopia"
    APP_VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.environ.get("SECRET_KEY", "eduaI-ethiopia-super-secret-dev-key-change-in-production-2026")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    ENVIRONMENT: str = os.environ.get(
        "ENVIRONMENT",
        "production" if _IS_VERCEL else "development",
    )
    DEBUG: bool = ENVIRONMENT != "production"

    DEFAULT_ADMIN_EMAIL: str = os.environ.get("DEFAULT_ADMIN_EMAIL", "admin@eduai.et")
    DEFAULT_ADMIN_PASSWORD: str = os.environ.get("DEFAULT_ADMIN_PASSWORD", "Admin@123")

    DATABASE_URL: str = normalize_database_url(os.environ.get("DATABASE_URL"))
    DB_ECHO: bool = (
        os.environ["DB_ECHO"].lower() in {"1", "true", "yes"}
        if "DB_ECHO" in os.environ
        else (False if _IS_VERCEL else DEBUG)
    )

    CORS_ORIGINS: List[str] = [
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8000",
        "http://localhost:8081",
        "http://localhost:8082",
        "http://localhost:8083",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8000",
        "http://127.0.0.1:8081",
        "http://127.0.0.1:8082",
        "http://127.0.0.1:8083",
    ]

    OTP_LENGTH: int = 6
    OTP_EXPIRY_MINUTES: int = 10
    VERIFICATION_CODE_LENGTH: int = 32

    MAX_PAGE_SIZE: int = 200
    DEFAULT_PAGE_SIZE: int = 50

    UPLOAD_DIR: str = os.environ.get("UPLOAD_DIR", _DEFAULT_UPLOADS)
    MAX_UPLOAD_SIZE_MB: int = 25

    SUPPORTED_LOCALES: List[str] = ["en", "am"]
    DEFAULT_LOCALE: str = "en"

    AI_MODEL_NAME: str = "eduai-tutor-v1"
    QUESTION_GENERATOR_MODEL: str = "eduai-qgen-v1"
    ANALYTICS_MODEL: str = "eduai-analytics-v1"
    GEMINI_API_KEY: Optional[str] = os.environ.get("GEMINI_API_KEY", os.environ.get("GOOGLE_API_KEY"))
    GEMINI_MODEL: str = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")
    GOOGLE_CLIENT_ID: Optional[str] = os.environ.get(
        "GOOGLE_CLIENT_ID",
        os.environ.get("EXPO_PUBLIC_GOOGLE_CLIENT_ID"),
    )
    GOOGLE_CLIENT_ID: Optional[str] = os.environ.get("GOOGLE_CLIENT_ID", os.environ.get("GOOGLE_OAUTH_CLIENT_ID"))

    EMAIL_SMTP_HOST: Optional[str] = os.environ.get("EMAIL_SMTP_HOST")
    EMAIL_SMTP_PORT: int = int(os.environ.get("EMAIL_SMTP_PORT", "587"))
    EMAIL_SMTP_USER: Optional[str] = os.environ.get("EMAIL_SMTP_USER")
    EMAIL_SMTP_PASSWORD: Optional[str] = os.environ.get("EMAIL_SMTP_PASSWORD")
    EMAIL_FROM_ADDRESS: str = os.environ.get("EMAIL_FROM_ADDRESS", "noreply@eduai.et")
    EMAIL_FROM_NAME: str = "EduAI Ethiopia"

    PAYMENT_GATEWAY_API_KEY: Optional[str] = os.environ.get("PAYMENT_GATEWAY_API_KEY")
    PAYMENT_GATEWAY_SECRET: Optional[str] = os.environ.get("PAYMENT_GATEWAY_SECRET")
    DEFAULT_CURRENCY: str = "ETB"

    RATE_LIMIT_PER_MINUTE: int = 120
    AUTH_RATE_LIMIT_PER_MINUTE: int = 20

    CACHE_TTL_SECONDS: int = 300
    ENABLE_CACHE: bool = True

    LOG_LEVEL: str = os.environ.get("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[str] = os.environ.get("LOG_FILE", None if _IS_VERCEL else "./app.log")


settings = Settings()


__all__ = ["Settings", "settings"]
