import logging
import os
import shutil
import tempfile
from contextlib import contextmanager
from typing import Any, Generator

from sqlalchemy import Engine, create_engine, event, inspect
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from config.settings import normalize_database_url, settings

logger = logging.getLogger("eduai.db")
_BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _find_case_insensitive_file(directory: str, target_name: str) -> str:
    """Resolve filename case-insensitively on Linux (e.g. eduai.db -> eduaI.db)."""
    candidate = os.path.join(directory, target_name)
    if os.path.exists(candidate):
        return candidate
    target_lower = target_name.lower()
    try:
        for entry in os.listdir(directory):
            if entry.lower() == target_lower:
                return os.path.join(directory, entry)
    except OSError:
        pass
    return candidate


def _is_serverless() -> bool:
    return bool(
        os.environ.get("VERCEL")
        or os.environ.get("VERCEL_ENV")
        or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
    )


def resolve_engine_url(database_url: str | None = None) -> str:
    """Resolve DATABASE_URL, handling Linux case sensitivity and Vercel's read-only filesystem."""
    url = normalize_database_url(database_url if database_url is not None else settings.DATABASE_URL)
    if url.startswith("sqlite:///") and url != "sqlite:///:memory:":
        raw_path = url[len("sqlite:///") :]
        # Relative SQLite path (e.g. ./eduai.db or eduai.db, not /abs/path or C:/path)
        is_abs = raw_path.startswith("/") or (len(raw_path) >= 2 and raw_path[1] == ":")
        if not is_abs:
            rel_path = raw_path[2:] if raw_path.startswith("./") else raw_path
            source_path = _find_case_insensitive_file(_BACKEND_DIR, rel_path)
            if _is_serverless() or not os.access(_BACKEND_DIR, os.W_OK):
                tmp_path = os.path.join(tempfile.gettempdir(), os.path.basename(rel_path))
                if not os.path.exists(tmp_path) and os.path.isfile(source_path):
                    try:
                        # copyfile avoids preserving read-only permissions from /var/task
                        shutil.copyfile(source_path, tmp_path)
                        os.chmod(tmp_path, 0o666)
                    except OSError:
                        pass
                return f"sqlite:///{tmp_path.replace(chr(92), '/')}"
            return f"sqlite:///{source_path.replace(chr(92), '/')}"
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

    is_serverless = _is_serverless()
    return create_engine(
        url,
        echo=use_echo,
        pool_pre_ping=True,
        pool_size=5 if is_serverless else 20,
        max_overflow=5 if is_serverless else 30,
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
