# -*- coding: utf-8 -*-
"""Idempotent database initialization and curriculum seeding entrypoint for EduAI Ethiopia."""

from __future__ import annotations

import os
import sys
from datetime import datetime, timezone

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from config.settings import settings  # noqa: E402
from database.connection import SessionLocal, init_db  # noqa: E402
from models.course import Course, Lesson  # noqa: E402
from models.quiz import Question, Quiz  # noqa: E402
from models.user import User  # noqa: E402
from seed_curriculum import seed_curriculum  # noqa: E402
from services.auth_service import get_password_hash  # noqa: E402

CORE_TABLES = (
    "users",
    "courses",
    "lessons",
    "enrollments",
    "lesson_progress",
    "quizzes",
    "questions",
    "quiz_attempts",
)


def ensure_default_accounts() -> None:
    """Create default admin and educator accounts cleanly if not already present."""
    now = datetime.now(timezone.utc)
    db = SessionLocal()
    try:
        defaults = [
            {
                "email": settings.DEFAULT_ADMIN_EMAIL,
                "username": "eduai_admin",
                "full_name": "EduAI System Administrator",
                "first_name": "EduAI",
                "last_name": "Administrator",
                "role": "system_admin",
                "password": settings.DEFAULT_ADMIN_PASSWORD,
            },
            {
                "email": "teacher@eduai.et",
                "username": "eduai_teacher",
                "full_name": "Bright Mind Lead Educator",
                "first_name": "Bright",
                "last_name": "Educator",
                "role": "teacher",
                "password": "TeacherPassword123!",
            },
            {
                "email": "teststudent@eduai.et",
                "username": "teststudent",
                "full_name": "Abebe Bikila",
                "first_name": "Abebe",
                "last_name": "Bikila",
                "role": "student",
                "grade_level": "Grade 12",
                "password": "Password123!",
            },
        ]
        for acct in defaults:
            existing = db.query(User).filter(User.email == acct["email"]).first()
            if existing:
                continue
            user = User(
                email=acct["email"],
                username=acct["username"],
                password_hash=get_password_hash(acct["password"]),
                full_name=acct["full_name"],
                first_name=acct["first_name"],
                last_name=acct["last_name"],
                role=acct["role"],
                grade_level=acct.get("grade_level"),
                is_active=True,
                is_verified=True,
                created_at=now,
                updated_at=now,
            )
            db.add(user)
        db.commit()
    finally:
        db.close()


def seed_db() -> dict[str, int | list[str]]:
    """Initialize SQLAlchemy schema and idempotently seed Grades 8–12 courses, chapters, lessons, and exams."""
    tables = init_db()
    missing_tables = [t for t in CORE_TABLES if t not in tables]
    if missing_tables:
        raise RuntimeError(f"Missing core database tables after init_db(): {missing_tables}")

    ensure_default_accounts()
    seed_curriculum()

    db = SessionLocal()
    try:
        courses_count = db.query(Course).filter(Course.is_published.is_(True), Course.deleted_at.is_(None)).count()
        lessons_count = db.query(Lesson).filter(Lesson.is_published.is_(True)).count()
        quizzes_count = db.query(Quiz).filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None)).count()
        questions_count = db.query(Question).filter(Question.is_active.is_(True), Question.deleted_at.is_(None)).count()
        users_count = db.query(User).count()
    finally:
        db.close()

    return {
        "tables": tables,
        "users": users_count,
        "courses": courses_count,
        "lessons": lessons_count,
        "quizzes": quizzes_count,
        "questions": questions_count,
    }


if __name__ == "__main__":
    summary = seed_db()
    print("\n=== seed_db.py Complete ===")
    print(f"  DATABASE_URL:  {settings.DATABASE_URL}")
    print(f"  Core tables:   {', '.join(t for t in CORE_TABLES if t in summary['tables'])}")
    print(
        f"  Counts:        users={summary['users']}, courses={summary['courses']}, "
        f"lessons={summary['lessons']}, quizzes={summary['quizzes']}, questions={summary['questions']}"
    )
