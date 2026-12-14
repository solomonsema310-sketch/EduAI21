"""Root launcher for idempotent EduAI database initialization & seeding."""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(ROOT_DIR, "eduaI_ethiopia")

os.chdir(BACKEND_DIR)
sys.path.insert(0, BACKEND_DIR)

from config.settings import settings  # noqa: E402
from seed_db import CORE_TABLES, seed_db  # noqa: E402

if __name__ == "__main__":
    summary = seed_db()
    print("\n=== seed_db.py Complete ===")
    print(f"  DATABASE_URL:  {settings.DATABASE_URL}")
    print(f"  Core tables:   {', '.join(t for t in CORE_TABLES if t in summary['tables'])}")
    print(
        f"  Counts:        users={summary['users']}, courses={summary['courses']}, "
        f"lessons={summary['lessons']}, quizzes={summary['quizzes']}, questions={summary['questions']}"
    )
