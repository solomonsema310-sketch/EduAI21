from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Body, Depends, File, Form, HTTPException, Query, UploadFile, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from api.middlewares.auth_middleware import RequireRole, get_current_user
from database.connection import get_db
from models.course import Course, Enrollment
from models.quiz import Question, Quiz, QuizAttempt, StudentAnswer
from services.exam_service import exam_service
from services.portal_service import get_randomized_subject_exam, grade_and_save_submission
from utils.constants import ROLE_STUDENT

router = APIRouter(prefix="/exams", tags=["Exams"])
require_student = RequireRole(ROLE_STUDENT)


def _quiz_data(quiz: Quiz, question_count: int | None = None) -> dict[str, Any]:
    return {
        "id": quiz.id,
        "title": quiz.title,
        "description": quiz.description,
        "instructions": quiz.instructions,
        "subject": quiz.subject,
        "grade_level": quiz.grade_level,
        "difficulty": quiz.difficulty,
        "course_id": quiz.course_id,
        "lesson_id": quiz.lesson_id,
        "time_limit_minutes": quiz.time_limit_minutes,
        "passing_score_percent": quiz.passing_score_percent,
        "max_attempts": quiz.max_attempts,
        "question_count": question_count,
    }


def _attempt_data(attempt: QuizAttempt, quiz: Quiz) -> dict[str, Any]:
    return {
        "id": attempt.id,
        "quiz_id": quiz.id,
        "quiz_title": quiz.title,
        "subject": quiz.subject,
        "attempt_number": attempt.attempt_number,
        "status": attempt.status,
        "score_percent": attempt.score_percent,
        "marks_obtained": attempt.marks_obtained,
        "total_marks": attempt.total_marks,
        "is_passed": attempt.is_passed,
        "correct_count": attempt.correct_count,
        "incorrect_count": attempt.incorrect_count,
        "unanswered_count": attempt.unanswered_count,
        "time_spent_seconds": attempt.time_spent_seconds,
        "started_at": attempt.started_at.isoformat() if attempt.started_at else None,
        "submitted_at": attempt.submitted_at.isoformat() if attempt.submitted_at else None,
        "overall_feedback": attempt.overall_feedback,
        "flagged_question_ids": exam_service.get_flagged_question_ids(attempt),
    }


def _can_access_quiz(db: Session, quiz: Quiz, user_id: int) -> bool:
    if quiz.course_id is None:
        return True
    course = db.get(Course, quiz.course_id)
    if course is not None and course.deleted_at is None and course.is_free:
        return True
    return (
        db.query(Enrollment.id)
        .filter(
            Enrollment.user_id == user_id,
            Enrollment.course_id == quiz.course_id,
            Enrollment.status != "dropped",
        )
        .first()
        is not None
    )


@router.get("")
async def list_exams(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    grade_level: str | None = Query(None),
    subject: str | None = Query(None),
    all_exams: bool = Query(False),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    enrolled_courses = select(Enrollment.course_id).where(
            Enrollment.user_id == current_user.id,
            Enrollment.status != "dropped",
    )
    query = (
        db.query(Quiz)
        .filter(
            Quiz.is_published.is_(True),
            Quiz.deleted_at.is_(None),
        )
    )
    if not all_exams:
        query = query.filter(or_(Quiz.course_id.is_(None), Quiz.course_id.in_(enrolled_courses)))
    if grade_level:
        query = query.filter(Quiz.grade_level == grade_level)
    if subject:
        query = query.filter(Quiz.subject == subject)
    total = query.count()
    start = (page - 1) * page_size
    items = []
    quizzes = (
        query.order_by(Quiz.course_id.is_(None).desc(), Quiz.created_at.desc())
        .offset(start)
        .limit(page_size)
        .all()
    )
    for quiz in quizzes:
        count = (
            db.query(Question.id)
            .filter(
                Question.quiz_id == quiz.id,
                Question.is_active.is_(True),
                Question.deleted_at.is_(None),
            )
            .count()
        )
        items.append(_quiz_data(quiz, count))
    return {
        "success": True,
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
        },
    }


@router.post("/generate-from-file", status_code=status.HTTP_201_CREATED)
async def generate_exam_from_file(
    file: UploadFile = File(...),
    title: str = Form("Generated Exam"),
    subject: str | None = Form(None),
    grade_level: str | None = Form(None),
    count: int = Form(10),
    difficulty: str = Form("medium"),
    is_published: bool = Form(True),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    if count < 1 or count > 50:
        raise HTTPException(status_code=422, detail="Question count must be between 1 and 50.")
    if difficulty not in {"easy", "medium", "hard"}:
        raise HTTPException(status_code=422, detail="Difficulty must be easy, medium, or hard.")

    content = await file.read()
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File size must be 10 MB or less.")
    try:
        result = exam_service.create_exam_from_document(
            db,
            filename=file.filename or "",
            content=content,
            title=title,
            subject=subject,
            grade_level=grade_level,
            count=count,
            difficulty=difficulty,
            is_published=is_published,
            created_by=int(current_user.id),
        )
    except ValueError as exc:
        detail = str(exc)
        code = 400 if ("PDF" in detail or "PPTX" in detail or "empty" in detail) else 422
        raise HTTPException(status_code=code, detail=detail) from exc

    quiz = result["quiz"]
    return {
        "success": True,
        "data": {
            **_quiz_data(quiz, result["questions_generated"]),
            "questions_generated": result["questions_generated"],
            "source_text_chars": result["source_text_chars"],
        },
    }


@router.get("/subject/{subject}")
async def get_exam_by_subject(
    subject: str,
    limit: int = Query(60, ge=1, le=100),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    return {
        "success": True,
        "data": get_randomized_subject_exam(db, subject, limit=limit),
    }


@router.post("/submit")
async def submit_subject_exam(
    payload: dict[str, Any] = Body(...),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    return {
        "success": True,
        "data": grade_and_save_submission(db, user_id=int(current_user.id), payload=payload),
    }


@router.get("/results")
async def list_exam_results(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    query = (
        db.query(QuizAttempt, Quiz)
        .join(Quiz, Quiz.id == QuizAttempt.quiz_id)
        .filter(QuizAttempt.user_id == current_user.id, QuizAttempt.status == "completed")
    )
    total = query.count()
    rows = (
        query.order_by(QuizAttempt.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return {
        "success": True,
        "data": {
            "items": [_attempt_data(attempt, quiz) for attempt, quiz in rows],
            "total": total,
            "page": page,
            "page_size": page_size,
        },
    }


@router.get("/{quiz_id}")
async def get_exam(
    quiz_id: int,
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    quiz = db.get(Quiz, quiz_id)
    if quiz is None or not quiz.is_published or quiz.deleted_at is not None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")
    if not _can_access_quiz(db, quiz, int(current_user.id)):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Enroll in the course to access this exam.")
    questions = (
        db.query(Question)
        .filter(
            Question.quiz_id == quiz.id,
            Question.is_active.is_(True),
            Question.deleted_at.is_(None),
        )
        .order_by(Question.display_order, Question.id)
        .all()
    )
    return {
        "success": True,
        "data": {
            **_quiz_data(quiz, len(questions)),
            "questions": [exam_service.sanitize_question(question) for question in questions],
        },
    }


@router.post("/{quiz_id}/attempts", status_code=status.HTTP_201_CREATED)
async def start_exam_attempt(
    quiz_id: int,
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    quiz = db.get(Quiz, quiz_id)
    if quiz is None or not quiz.is_published or quiz.deleted_at is not None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")
    if not _can_access_quiz(db, quiz, int(current_user.id)):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Enroll in the course to take this exam.")

    attempts_query = db.query(QuizAttempt).filter(
        QuizAttempt.quiz_id == quiz.id,
        QuizAttempt.user_id == current_user.id,
    )
    existing_in_progress = (
        attempts_query.filter(QuizAttempt.status == "in_progress")
        .order_by(QuizAttempt.id.desc())
        .first()
    )
    questions = (
        db.query(Question)
        .filter(
            Question.quiz_id == quiz.id,
            Question.is_active.is_(True),
            Question.deleted_at.is_(None),
        )
        .order_by(Question.display_order, Question.id)
        .all()
    )
    if not questions:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This exam has no active questions.")

    if existing_in_progress is not None:
        return {
            "success": True,
            "data": {
                **_attempt_data(existing_in_progress, quiz),
                "time_limit_minutes": quiz.time_limit_minutes,
                "questions": [exam_service.sanitize_question(question) for question in questions],
            },
        }

    attempt_number = attempts_query.count() + 1
    if attempt_number > quiz.max_attempts:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Maximum attempts reached.")

    enrollment = None
    if quiz.course_id is not None:
        enrollment = (
            db.query(Enrollment)
            .filter(
                Enrollment.user_id == current_user.id,
                Enrollment.course_id == quiz.course_id,
                Enrollment.status != "dropped",
            )
            .first()
        )

    attempt = QuizAttempt(
        quiz_id=quiz.id,
        user_id=current_user.id,
        enrollment_id=enrollment.id if enrollment else None,
        attempt_number=attempt_number,
        status="in_progress",
        started_at=datetime.now(timezone.utc),
        total_marks=sum(float(question.marks or 0) for question in questions),
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return {
        "success": True,
        "data": {
            **_attempt_data(attempt, quiz),
            "time_limit_minutes": quiz.time_limit_minutes,
            "questions": [exam_service.sanitize_question(question) for question in questions],
        },
    }


@router.get("/attempts/{attempt_id}/question/{question_number}")
async def get_exam_attempt_question(
    attempt_id: int,
    question_number: int,
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    if question_number < 1:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="question_number must be at least 1.")
    try:
        data = exam_service.get_single_question_for_attempt(
            db,
            attempt_id=attempt_id,
            user_id=int(current_user.id),
            question_number=question_number,
        )
    except LookupError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    return {"success": True, "data": data}


@router.post("/attempts/{attempt_id}/questions/{question_id}/flag")
async def flag_exam_question(
    attempt_id: int,
    question_id: int,
    payload: dict[str, Any] = Body(default={}),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    flagged = payload.get("flagged") if isinstance(payload, dict) else None
    try:
        data = exam_service.toggle_question_flag(
            db,
            attempt_id=attempt_id,
            user_id=int(current_user.id),
            question_id=question_id,
            flagged=flagged,
        )
    except LookupError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    return {"success": True, "data": data}


@router.post("/attempts/{attempt_id}/check-question")
async def check_exam_question(
    attempt_id: int,
    payload: dict[str, Any] = Body(...),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    raw_question_id = payload.get("question_id")
    try:
        question_id = int(raw_question_id)
    except (TypeError, ValueError):
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="question_id must be an integer.")

    answer_value = payload.get("answer")
    if answer_value is None or (isinstance(answer_value, str) and not answer_value.strip()):
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Select or enter an answer before checking.")

    try:
        data = exam_service.check_question_answer(
            db,
            attempt_id=attempt_id,
            user_id=int(current_user.id),
            question_id=question_id,
            answer_value=answer_value,
        )
    except LookupError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    return {"success": True, "data": data}


@router.post("/attempts/{attempt_id}/submit")
async def submit_exam_attempt(
    attempt_id: int,
    payload: dict[str, Any] = Body(...),
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    attempt = db.get(QuizAttempt, attempt_id)
    if attempt is None or attempt.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam attempt not found.")
    if attempt.status != "in_progress":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This exam attempt has already been submitted.")
    quiz = db.get(Quiz, attempt.quiz_id)
    if quiz is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")

    raw_answers = payload.get("answers", {})
    if isinstance(raw_answers, list):
        if any(not isinstance(item, dict) or item.get("question_id") is None for item in raw_answers):
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Each answer must include a question_id.")
        answer_map = {
            str(item.get("question_id")): item.get("answer")
            for item in raw_answers
            if isinstance(item, dict) and item.get("question_id") is not None
        }
    elif isinstance(raw_answers, dict):
        answer_map = raw_answers
    else:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Answers must be an object or list.")
    questions = (
        db.query(Question)
        .filter(
            Question.quiz_id == quiz.id,
            Question.is_active.is_(True),
            Question.deleted_at.is_(None),
        )
        .order_by(Question.display_order, Question.id)
        .all()
    )
    valid_ids = {str(question.id) for question in questions}
    if set(answer_map) - valid_ids:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Answer references a question outside this exam.")
    raw_time_spent = payload.get("time_spent_seconds", 0)
    try:
        time_spent_seconds = int(raw_time_spent or 0)
    except (TypeError, ValueError):
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="time_spent_seconds must be a non-negative integer.")
    if time_spent_seconds < 0 or time_spent_seconds > 86400:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="time_spent_seconds must be between 0 and 86400.")

    correct_count = 0
    incorrect_count = 0
    unanswered_count = 0
    marks_obtained = 0.0
    total_marks = sum(float(question.marks or 0) for question in questions)
    for question in questions:
        value = answer_map.get(str(question.id))
        answered = value is not None and value != ""
        if not answered:
            unanswered_count += 1
            correct = False
            earned = 0.0
        else:
            earned, correct = exam_service.calculate_question_marks(question, value)
            if correct:
                correct_count += 1
            else:
                incorrect_count += 1
        marks_obtained += max(0.0, float(earned))
        db.add(
            StudentAnswer(
                attempt_id=attempt.id,
                question_id=question.id,
                user_id=current_user.id,
                answer_value=value,
                answer_text=value if isinstance(value, str) else None,
                is_answered=answered,
                is_correct=correct,
                marks_allocated=float(question.marks or 0),
                marks_obtained=float(earned),
                auto_feedback=question.explanation if quiz.show_explanations else None,
                graded_at=datetime.now(timezone.utc),
            )
        )

    if total_marks <= 0:
        total_marks = 1.0
    score_percent = round(marks_obtained / total_marks * 100, 2)
    attempt.status = "completed"
    attempt.submitted_at = datetime.now(timezone.utc)
    attempt.graded_at = attempt.submitted_at
    attempt.time_spent_seconds = time_spent_seconds
    attempt.total_marks = total_marks
    attempt.marks_obtained = round(marks_obtained, 2)
    attempt.score_percent = score_percent
    attempt.is_passed = score_percent >= float(quiz.passing_score_percent or 0)
    attempt.correct_count = correct_count
    attempt.incorrect_count = incorrect_count
    attempt.unanswered_count = unanswered_count
    attempt.overall_feedback = (
        f"Congratulations! You passed with {score_percent}%."
        if attempt.is_passed
        else f"You scored {score_percent}%. Review the material and try again."
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    answers_by_question = {
        answer.question_id: answer
        for answer in db.query(StudentAnswer).filter(StudentAnswer.attempt_id == attempt.id).all()
    }
    review = exam_service.build_attempt_review(attempt, quiz, questions, answers_by_question)
    return {
        "success": True,
        "data": {**_attempt_data(attempt, quiz), "review": review},
    }


@router.get("/attempts/{attempt_id}/result")
async def get_exam_attempt(
    attempt_id: int,
    current_user=Depends(require_student),
    db: Session = Depends(get_db),
):
    attempt = db.get(QuizAttempt, attempt_id)
    if attempt is None or attempt.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam attempt not found.")
    quiz = db.get(Quiz, attempt.quiz_id)
    if quiz is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")
    data = _attempt_data(attempt, quiz)
    if attempt.status == "completed":
        ordered_questions = (
            db.query(Question)
            .filter(Question.quiz_id == quiz.id)
            .order_by(Question.display_order, Question.id)
            .all()
        )
        answers_by_question = {
            answer.question_id: answer
            for answer in db.query(StudentAnswer).filter(StudentAnswer.attempt_id == attempt.id).all()
        }
        data["review"] = exam_service.build_attempt_review(attempt, quiz, ordered_questions, answers_by_question)
    return {"success": True, "data": data}
