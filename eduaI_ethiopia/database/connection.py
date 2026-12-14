import logging
import os
from contextlib import contextmanager
from typing import Any, Generator

from sqlalchemy import Engine, create_engine, event, inspect
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from config.settings import normalize_database_url, settings

logger = logging.getLogger("eduai.db")
_BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resolve_engine_url(database_url: str | None = None) -> str:
    """Resolve DATABASE_URL, anchoring relative SQLite ./ files cleanly inside backend dir."""
    url = normalize_database_url(database_url if database_url is not None else settings.DATABASE_URL)
    if url.startswith("sqlite:///./"):
        rel_path = url[len("sqlite:///./") :]
        abs_path = os.path.join(_BACKEND_DIR, rel_path).replace("\\", "/")
        return f"sqlite:///{abs_path}"
    return url


def build_engine(database_url: str | None = None, echo: bool | None = None) -> Engine:
    """Create a SQLAlchemy engine for SQLite (dev) or PostgreSQL (production)."""
    url = resolve_engine_url(database_url)
    use_echo = settings.DB_ECHO if echo is None else echo

    if url.startswith("sqlite"):
        db_engine = create_engine(
            url,
            echo=use_echo,
            connect_args={"check_same_thread": False},
            future=True,
        )

        @event.listens_for(db_engine, "connect")
        def _set_sqlite_pragmas(dbapi_connection, connection_record):
            try:
                cursor = dbapi_connection.cursor()
                cursor.execute("PRAGMA journal_mode=WAL;")
                cursor.execute("PRAGMA foreign_keys=ON;")
                cursor.close()
            except Exception:
                pass

        return db_engine

    return create_engine(
        url,
        echo=use_echo,
        pool_pre_ping=True,
        pool_size=20,
        max_overflow=30,
        future=True,
    )


engine = build_engine()


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
    class_=Session,
)


Base = declarative_base()


def get_db() -> Generator[Session, Any, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, Any, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db(target_engine: Engine | None = None) -> list[str]:
    """Import all ORM models cleanly and ensure core database tables exist."""
    import models  # noqa: F401 - registers User, Course, Lesson, Enrollment, LessonProgress, Quiz, Question, QuizAttempt, Payment, Notification tables

    bind_engine = target_engine or engine
    try:
        Base.metadata.create_all(bind=bind_engine)
        return sorted(inspect(bind_engine).get_table_names())
    except Exception as exc:
        logger.error("Failed to initialize database schema: %s", exc)
        raise


def dispose_engine() -> None:
    engine.dispose()


__all__ = [
    "engine",
    "build_engine",
    "resolve_engine_url",
    "SessionLocal",
    "Base",
    "get_db",
    "get_db_context",
    "init_db",
    "dispose_engine",
]
