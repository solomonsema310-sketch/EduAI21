import os
import sys

import uvicorn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "eduaI_ethiopia")

os.chdir(BACKEND_DIR)
sys.path.insert(0, BACKEND_DIR)

from database.connection import engine, init_db  # noqa: E402
from logging_setup import check_db_connection, setup_logging, write_health_check_log  # noqa: E402
from main import app  # noqa: E402

logger = setup_logging()


def bootstrap_server() -> None:
    """Initialize database schema, verify connection, and write initial health snapshot."""
    init_db()
    db_ok, db_status = check_db_connection(engine)
    if db_ok:
        print(db_status)
        logger.info("Database verified: %s", db_status)
    else:
        print(f"Database check warning: {db_status}")
        logger.error("Database check failed: %s", db_status)

    write_health_check_log(
        {
            "success": db_ok,
            "status": "healthy" if db_ok else "degraded",
            "database": db_status,
            "server": "EduAI Ethiopia",
        }
    )


if __name__ == "__main__":
    print("Starting EduAI Ethiopia Server...")
    bootstrap_server()
    print("App loaded successfully. Starting uvicorn on http://127.0.0.1:8000 ...")
    print("Swagger UI documentation available at http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
