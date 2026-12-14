from .connection import (
    create_engine, SessionLocal, Base, get_db, get_db_context, init_db,
)


def __getattr__(name: str):
    if name in {"BaseRepository", "UserRepository"}:
        from . import repositories

        return getattr(repositories, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "create_engine", "SessionLocal", "Base", "get_db", "get_db_context", "init_db",
    "BaseRepository", "UserRepository",
]
