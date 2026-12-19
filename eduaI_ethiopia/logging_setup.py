# -*- coding: utf-8 -*-
"""Centralized structured logging and health-check persistence for EduAI Ethiopia."""

from __future__ import annotations

import json
import logging
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy import text

BACKEND_DIR = Path(__file__).resolve().parent
ROOT_DIR = BACKEND_DIR.parent
SERVER_LOG_PATH = ROOT_DIR / "server_log.txt"
HEALTH_CHECK_PATH = ROOT_DIR / "health_check.txt"

_LOGGING_CONFIGURED = False


def _is_serverless() -> bool:
    return bool(
        os.environ.get("VERCEL")
        or os.environ.get("VERCEL_ENV")
        or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
    )


def setup_logging(level: int = logging.INFO) -> logging.Logger:
    """Configure console logging and add server_log.txt when the filesystem allows it."""
    global _LOGGING_CONFIGURED
    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    if not _LOGGING_CONFIGURED:
        if not any(
            isinstance(h, logging.StreamHandler) and not isinstance(h, logging.FileHandler)
            for h in root_logger.handlers
        ):
            console_handler = logging.StreamHandler()
            console_handler.setLevel(level)
            console_handler.setFormatter(formatter)
            root_logger.addHandler(console_handler)

        if not _is_serverless():
            existing_file_paths = {
                os.path.abspath(getattr(h, "baseFilename", ""))
                for h in root_logger.handlers
                if isinstance(h, logging.FileHandler)
            }
            target_path = os.path.abspath(str(SERVER_LOG_PATH))
            if target_path not in existing_file_paths:
                try:
                    SERVER_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
                    file_handler = logging.FileHandler(target_path, mode="a", encoding="utf-8")
                except OSError as exc:
                    root_logger.warning("Could not open server_log.txt; using console logging: %s", exc)
                else:
                    file_handler.setLevel(level)
                    file_handler.setFormatter(formatter)
                    root_logger.addHandler(file_handler)

        # Prevent SQLAlchemy echo=True from duplicating queries via root propagation
        logging.getLogger("sqlalchemy.engine").propagate = False

        _LOGGING_CONFIGURED = True

    return logging.getLogger("eduai")


def check_db_connection(db_engine: Any) -> tuple[bool, str]:
    """Verify database connectivity by executing SELECT 1."""
    try:
        with db_engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return True, "Connect DB!"
    except Exception as exc:
        logging.getLogger("eduai.db").error("Database connection check failed: %s", exc)
        return False, str(exc)


def write_health_check_log(payload: dict[str, Any]) -> None:
    """Persist structured health status output to health_check.txt (or /tmp on serverless)."""
    target_path = (
        Path(tempfile.gettempdir()) / "eduai_health_check.txt"
        if _is_serverless()
        else HEALTH_CHECK_PATH
    )
    try:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).isoformat()
        line = f"[{timestamp}] {json.dumps(payload, ensure_ascii=False)}\n"
        with open(target_path, "w", encoding="utf-8") as fh:
            fh.write("EduAI Ethiopia - Health Check Report\n")
            fh.write("=" * 50 + "\n")
            fh.write(line)
            fh.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    except Exception as exc:
        logging.getLogger("eduai.health").warning("Could not write health_check.txt: %s", exc)
