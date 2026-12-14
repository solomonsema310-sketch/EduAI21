from typing import Any, Optional

from config.settings import settings


DATABASE_CONFIG: dict[str, Any] = {
    "url": settings.DATABASE_URL,
    "echo": settings.DB_ECHO,
    "pool_pre_ping": not settings.DATABASE_URL.startswith("sqlite"),
    "pool_size": 20,
    "max_overflow": 30,
}


def get_database_url() -> str:
    return settings.DATABASE_URL


__all__ = ["DATABASE_CONFIG", "get_database_url"]
