from __future__ import annotations

from typing import Any, Optional
from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from api.middlewares.auth_middleware import get_current_user
from database.connection import get_db
from ai.tutor import ai_tutor
from ai.gemini_client import gemini_client
from models.course import Lesson, Course
from models.quiz import QuizAttempt, Quiz
from services.portal_service import explain_question_or_concept, generate_student_study_plan

router = APIRouter(prefix="/ai", tags=["AI Learning & Gemini"])


@router.get("/status")
async def ai_status():
    """Returns AI model and Gemini integration status."""
    return {
        "success": True,
        "data": {
            "gemini_configured": gemini_client.is_configured,
            "model": gemini_client.model,
            "curriculum_engine": "Ethiopian National Curriculum (Grades 8-12)",
            "supported_grades": ["Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12"],
            "supported_languages": ["en", "am"],
            "features": [
                "Interactive Socratic Tutor",
                "Concept Explanation",
                "Dynamic Question Generation",
                "Lesson Summarizer",
                "Exam Performance Diagnostics",
            ],
        },
    }


@router.post("/tutor")
@router.post("/tutor/chat")
async def tutor_chat(
    payload: dict[str, Any] = Body(...),
    current_user=Depends(get_current_user),
):
    message = str(payload.get("message") or "").strip()
    if not message:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="A message is required.",
        )
    if len(message) > 4000:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Messages must be 4000 characters or fewer.",
        )
    context = payload.get("context")
    if context is None and (payload.get("grade_level") or payload.get("language")):
        context = {
            k: v
            for k, v in {
                "grade_level": payload.get("grade_level"),
                "language": payload.get("language"),
            }.items()
            if v
        }
    elif context is not None and not isinstance(context, dict):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Context must be an object.",
        )
    result = ai_tutor.generate_response(
        student_id=int(current_user.id),
        message=message,
        subject=payload.get("subject"),
        context=context,
        include_sources=bool(payload.get("include_sources", False)),
    )
    return {"success": True, "data": result}


@router.get("/tutor/history")
async def tutor_history(current_user=Depends(get_current_user)):
    history = ai_tutor.get_conversation_history(int(current_user.id))
    return {"success": True, "data": {"items": history, "total": len(history)}}


@router.delete("/tutor/history")
async def clear_tutor_history(current_user=Depends(get_current_user)):
    ai_tutor.clear_conversation_history(int(current_user.id))
    return {"success": True, "message": "Tutor conversation cleared."}


@router.post("/explain")
async def explain_concept(
    payload: dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Provides a Gemini AI explanation of any exam question or academic concept."""
    result = explain_question_or_concept(db, payload)
    return {"success": True, "data": result}


@router.post("/study-plan")
async def study_plan_route(
    payload: dict[str, Any] = Body(default={}),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Generates a targeted study plan from the student's recent exam scores."""
    plan = generate_student_study_plan(db, user_id=int(current_user.id), payload=payload or {})
    return {"success": True, "data": plan}


@router.post("/generate-questions")
async def generate_questions_route(
    payload: dict[str, Any] = Body(...),
    current_user=Depends(get_current_user),
):
    """Generates custom practice questions using Gemini AI for any subject."""
    topic = str(payload.get("topic") or "General Knowledge").strip()
    subject = payload.get("subject")
    grade_level = payload.get("grade_level")
    count = min(10, max(1, int(payload.get("count", 3))))
    difficulty = payload.get("difficulty", "medium")

    questions = gemini_client.generate_quiz_questions(
        topic=topic,
        subject=subject,
        grade_level=grade_level,
        count=count,
        difficulty=difficulty,
    )
    return {
        "success": True,
        "data": {
            "topic": topic,
            "subject": subject,
            "grade_level": grade_level,
            "count": len(questions),
            "questions": questions,
        },
    }


@router.post("/summarize-lesson")
async def summarize_lesson(
    payload: dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Generates a study revision summary of a lesson."""
    lesson_id = payload.get("lesson_id")
    title = payload.get("title")
    content = payload.get("content")

    if lesson_id:
        lesson = db.get(Lesson, int(lesson_id))
        if lesson:
            title = lesson.title
            content = lesson.content_text or lesson.description

    if not title and not content:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="lesson_id or title/content is required.",
        )

    prompt = (
        f"Provide a concise, high-yield study summary for Ethiopian students for the lesson:\n"
        f"Title: {title}\n"
        f"Content: {content or 'Core curriculum topic'}\n"
        f"Format with: Key Concepts, Core Formulae/Definitions, Common Exam Pitfalls, 1 Practice Tip."
    )
    summary_text = gemini_client.generate_content(prompt)
    if not summary_text:
        summary_text = (
            f"**Study Summary: {title}**\n\n"
            f"• **Key Concept:** Essential unit in the curriculum.\n"
            f"• **Main Takeaway:** Review the definitions and step-by-step methods outlined in the lesson.\n"
            f"• **Exam Tip:** Practice the associated quiz questions to test your understanding."
        )

    return {
        "success": True,
        "data": {
            "title": title,
            "summary": summary_text,
            "model": gemini_client.model,
        },
    }


@router.post("/exam-feedback")
async def exam_feedback(
    payload: dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Provides personalized AI diagnosis and revision guidance for an exam attempt."""
    attempt_id = payload.get("attempt_id")
    if not attempt_id:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="attempt_id is required.",
        )

    attempt = db.get(QuizAttempt, int(attempt_id))
    if not attempt or attempt.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam attempt not found.",
        )

    quiz = db.get(Quiz, attempt.quiz_id) if attempt.quiz_id else None
    quiz_title = quiz.title if quiz else "Assessment"
    score = attempt.score_percent or 0.0

    prompt = (
        f"A student took the exam '{quiz_title}' ({quiz.grade_level if quiz else 'Secondary'}) "
        f"and scored {score:.1f}%. Passed: {attempt.is_passed}.\n"
        f"Provide personalized, encouraging pedagogical feedback in 3-4 bullet points on what to revise."
    )
    ai_feedback = gemini_client.generate_content(prompt)
    if not ai_feedback:
        if attempt.is_passed:
            ai_feedback = f"Outstanding performance on {quiz_title}! You scored {score:.1f}%. Keep maintaining this momentum for the upcoming national exams."
        else:
            ai_feedback = f"You scored {score:.1f}% on {quiz_title}. Review the chapter formulas and try taking the practice quiz once more to reinforce key concepts."

    return {
        "success": True,
        "data": {
            "quiz_title": quiz_title,
            "score_percent": score,
            "is_passed": attempt.is_passed,
            "diagnostic_feedback": ai_feedback,
            "model": gemini_client.model,
        },
    }
