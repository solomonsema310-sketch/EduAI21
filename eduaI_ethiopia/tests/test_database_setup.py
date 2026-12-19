from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import inspect, text

from config.settings import normalize_database_url, settings
from database.connection import build_engine, init_db, resolve_engine_url
from main import app


CORE_TABLES = {
    "users",
    "courses",
    "lessons",
    "enrollments",
    "lesson_progress",
    "quizzes",
    "questions",
    "quiz_attempts",
}


def test_database_url_defaults_and_normalization() -> None:
    """DATABASE_URL defaults to sqlite:///./eduai.db and normalizes postgres:// URLs."""
    assert settings.DATABASE_URL == "sqlite:///./eduai.db"
    assert normalize_database_url(None) == "sqlite:///./eduai.db"
    assert normalize_database_url("") == "sqlite:///./eduai.db"
    assert normalize_database_url("postgres://user:pass@host:5432/eduai") == "postgresql://user:pass@host:5432/eduai"


def test_build_engine_sqlite_connect_args_and_postgresql_pooling() -> None:
    """SQLite applies check_same_thread=False while PostgreSQL uses pooled settings without check_same_thread."""
    with patch("database.connection.create_engine") as mock_create, patch("database.connection.event.listens_for"):
        build_engine("sqlite:///./test_local.db", echo=False)
        sqlite_args, sqlite_kwargs = mock_create.call_args
        assert sqlite_args[0].startswith("sqlite:///")
        assert sqlite_kwargs["connect_args"] == {"check_same_thread": False}

    with patch("database.connection.create_engine") as mock_create:
        build_engine("postgresql+psycopg://postgres:secret@localhost:5432/eduai", echo=False)
        pg_args, pg_kwargs = mock_create.call_args
        assert pg_args[0] == "postgresql+psycopg://postgres:secret@localhost:5432/eduai"
        assert "connect_args" not in pg_kwargs
        assert pg_kwargs["pool_pre_ping"] is True
        assert pg_kwargs["pool_size"] == 20
        assert pg_kwargs["max_overflow"] == 30


def test_init_db_initializes_all_core_tables_on_fresh_sqlite(tmp_path: Path) -> None:
    """init_db creates all core tables cleanly and enforces SQLite foreign keys."""
    db_file = tmp_path / "fresh_eduai.db"
    test_engine = build_engine(f"sqlite:///{db_file.as_posix()}", echo=False)
    try:
        tables = set(init_db(test_engine))
        assert CORE_TABLES.issubset(tables)
        assert set(inspect(test_engine).get_table_names()).issuperset(CORE_TABLES)

        with test_engine.connect() as conn:
            fk_enabled = conn.execute(text("PRAGMA foreign_keys")).scalar()
            assert fk_enabled == 1
    finally:
        test_engine.dispose()


def test_fastapi_startup_lifespan_initializes_database(tmp_path: Path) -> None:
    """FastAPI startup lifespan initializes core tables cleanly."""
    db_file = tmp_path / "lifespan.db"
    custom_engine = build_engine(f"sqlite:///{db_file.as_posix()}", echo=False)
    try:
        with patch("database.connection.engine", custom_engine), patch("main.engine", custom_engine):
            with TestClient(app) as tc:
                res = tc.get("/health")
                assert res.status_code == 200
                assert res.json()["database"] == "ok"
        assert CORE_TABLES.issubset(set(inspect(custom_engine).get_table_names()))
    finally:
        custom_engine.dispose()


def test_resolve_engine_url_anchors_relative_sqlite() -> None:
    resolved = resolve_engine_url("sqlite:///./eduai.db")
    assert resolved.endswith("/eduaI_ethiopia/eduai.db")


def test_resolve_engine_url_uses_temp_dir_on_vercel(tmp_path: Path, monkeypatch) -> None:
    import tempfile

    fake_tmp = tmp_path / "vercel_tmp"
    fake_tmp.mkdir()
    monkeypatch.setenv("VERCEL", "1")
    monkeypatch.setattr(tempfile, "gettempdir", lambda: str(fake_tmp))

    for url in ("sqlite:///./eduai.db", "sqlite:///eduai.db"):
        resolved = resolve_engine_url(url)
        expected_prefix = f"sqlite:///{fake_tmp.as_posix()}"
        assert resolved.startswith(expected_prefix)
        assert resolved.endswith("/eduai.db")
