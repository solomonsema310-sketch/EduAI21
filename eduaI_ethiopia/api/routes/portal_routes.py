# -*- coding: utf-8 -*-
"""Unified /api/* REST endpoints for Auth, 60-Question Exams, AI Study Assistant, Study Notes & Health."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, status
from sqlalchemy.orm import Session

from api.middlewares.auth_middleware import get_client_ip, get_current_user
from api.routes.auth_routes import _user_to_dict, _validate_email_format
from database.connection import engine, get_db
from logging_setup import check_db_connection, write_health_check_log
from models.quiz import Question, Quiz, QuizAttempt
from services.auth_service import auth_service
from services.portal_service import (
    explain_question_or_concept,
    generate_student_study_plan,
    get_randomized_subject_exam,
    get_subject_study_notes,
    grade_and_save_submission,
    list_subjects_summary,
)
from utils.constants import ROLE_STUDENT

router = APIRouter(tags=["EduAI Portal API"])


@router.get("/health")
def api_health(db: Session = Depends(get_db)) -> dict[str, Any]:
    """Verify DB connectivity, curriculum counts, and write snapshot to health_check.txt."""
    db_ok, db_msg = check_db_connection(engine)
    subjects_count = 0
    exams_count = 0
    questions_count = 0
    if db_ok:
        try:
            subjects_count = (
                db.query(Quiz.subject)
                .filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None), Quiz.subject.isnot(None))
                .distinct()
                .count()
            )
            exams_count = (
                db.query(Quiz)
                .filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None))
                .count()
            )
            questions_count = (
                db.query(Question)
                .filter(Question.is_active.is_(True), Question.deleted_at.is_(None))
                .count()
            )
        except Exception:
            pass

    payload: dict[str, Any] = {
        "success": db_ok,
        "status": "healthy" if db_ok else "degraded",
        "database": db_msg,
        "database_status": "ok" if db_ok else "error",
        "subjects_count": subjects_count,
        "exams_count": exams_count,
        "questions_count": questions_count,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    write_health_check_log(payload)
    return payload


@router.post("/auth/signup", status_code=status.HTTP_201_CREATED)
def api_signup(
    request: Request,
    payload: dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Register a student account with bcrypt hashing and return an active JWT session."""
    email = (payload.get("email") or "").strip()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email is required.",
        )
    _validate_email_format(email)
    password = payload.get("password")
    if not password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Password is required.",
        )

    accepted_fields = {"full_name", "username", "first_name", "last_name", "phone", "grade_level", "school"}
    data = {k: v for k, v in payload.items() if k in accepted_fields}
    data.update({"email": email, "password": password, "role": ROLE_STUDENT})

    new_user = auth_service.register_user(db, **data)
    ip_address = get_client_ip(request)
    login_result = auth_service.login(db, email=email, password=password, ip_address=ip_address)
    user_dict = _user_to_dict(new_user)
    return {
        "success": True,
        "message": "Student account created successfully.",
        "data": {
            "access_token": login_result.get("access_token") if login_result else None,
            "refresh_token": login_result.get("refresh_token") if login_result else None,
            "token_type": "bearer",
            "user": user_dict,
        },
    }


@router.post("/auth/login")
def api_login(
    request: Request,
    payload: dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Authenticate student by email or username and issue JWT access & refresh tokens."""
    identifier = (payload.get("email") or payload.get("username") or "").strip()
    password = payload.get("password")
    if not identifier or not password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email/username and password are required.",
        )

    ip_address = get_client_ip(request)
    result = auth_service.login(db, email=identifier, password=password, ip_address=ip_address)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials.",
        )
    user = result.get("user")
    return {
        "success": True,
        "message": "Login successful.",
        "data": {
            "access_token": result.get("access_token"),
            "refresh_token": result.get("refresh_token"),
            "token_type": "bearer",
            "user": _user_to_dict(user) if user else None,
        },
    }


@router.get("/subjects")
def api_list_subjects(db: Session = Depends(get_db)) -> dict[str, Any]:
    """List all Ethiopian curriculum subjects with total exam and question counts."""
    items = list_subjects_summary(db)
    return {
        "success": True,
        "data": {
            "items": items,
            "total": len(items),
        },
    }


@router.get("/exams/{subject}")
def api_get_subject_exam(
    subject: str,
    limit: int = Query(60, ge=1, le=100),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Serve a randomized 60-question exam for a subject without exposing answer keys."""
    exam_payload = get_randomized_subject_exam(db, subject, limit=limit)
    return {
        "success": True,
        "data": exam_payload,
    }


@router.post("/exams/submit")
def api_submit_exam(
    payload: dict[str, Any] = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Validate answers, grade exam, save attempt/answers to DB, and return detailed review."""
    graded = grade_and_save_submission(db, user_id=int(current_user.id), payload=payload)
    return {
        "success": True,
        "data": graded,
    }


@router.get("/results")
def api_get_my_results(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Return strictly the authenticated student's saved exam attempts and scores."""
    rows = (
        db.query(QuizAttempt, Quiz)
        .join(Quiz, Quiz.id == QuizAttempt.quiz_id)
        .filter(QuizAttempt.user_id == current_user.id, QuizAttempt.status == "completed")
        .order_by(QuizAttempt.created_at.desc())
        .all()
    )
    items = [
        {
            "attempt_id": attempt.id,
            "quiz_id": quiz.id,
            "quiz_title": quiz.title,
            "subject": quiz.subject,
            "score": attempt.marks_obtained,
            "total_marks": attempt.total_marks,
            "percentage": attempt.score_percent,
            "is_passed": attempt.is_passed,
            "correct_count": attempt.correct_count,
            "incorrect_count": attempt.incorrect_count,
            "unanswered_count": attempt.unanswered_count,
            "time_taken": attempt.time_spent_seconds,
            "submitted_at": attempt.submitted_at.isoformat() if attempt.submitted_at else None,
        }
        for attempt, quiz in rows
    ]
    avg = round(sum(float(i["percentage"] or 0) for i in items) / len(items), 2) if items else 0.0
    return {
        "success": True,
        "data": {
            "student_id": int(current_user.id),
            "items": items,
            "total": len(items),
            "average_percentage": avg,
        },
    }


@router.post("/ai/explain")
def api_ai_explain(
    payload: dict[str, Any] = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Provide step-by-step AI explanation for an exam question or curriculum concept."""
    explanation = explain_question_or_concept(db, payload)
    return {
        "success": True,
        "data": explanation,
    }


@router.post("/ai/study-plan")
def api_ai_study_plan(
    payload: dict[str, Any] = Body(default={}),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Analyze the student's recent scores and generate targeted study recommendations."""
    plan = generate_student_study_plan(db, user_id=int(current_user.id), payload=payload or {})
    return {
        "success": True,
        "data": plan,
    }


@router.get("/notes/{subject}")
def api_get_notes(
    subject: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Serve structured Ethiopian curriculum study notes and lesson summaries for a subject."""
    notes = get_subject_study_notes(db, subject)
    return {
        "success": True,
        "data": notes,
    }
