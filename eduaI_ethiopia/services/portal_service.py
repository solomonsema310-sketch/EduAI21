# -*- coding: utf-8 -*-
"""Shared business logic for subjects, 60-question exams, grading, notes, and AI study tools."""

from __future__ import annotations

import random
from datetime import datetime, timezone
from typing import Any, Optional

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from ai.gemini_client import SYSTEM_PROMPT_ETHIOPIAN_TUTOR, gemini_client
from curriculum_notes_data import get_structured_notes_for_lesson
from models.course import Course, Lesson
from models.quiz import Question, Quiz, QuizAttempt, StudentAnswer
from services.exam_service import exam_service

SUBJECT_ALIASES: dict[str, str] = {
    "math": "Mathematics",
    "maths": "Mathematics",
    "mathematics": "Mathematics",
    "physics": "Physics",
    "chemistry": "Chemistry",
    "chem": "Chemistry",
    "biology": "Biology",
    "bio": "Biology",
    "english": "English",
    "amharic": "Amharic",
    "history": "History",
    "geography": "Geography",
    "geo": "Geography",
    "economics": "Economics",
    "econ": "Economics",
    "it": "Information Technology",
    "ict": "Information Technology",
    "information technology": "Information Technology",
    "general science": "General Science",
    "science": "General Science",
    "social studies": "Social Studies",
    "citizenship": "Citizenship Education",
    "citizenship education": "Citizenship Education",
    "civics": "Citizenship Education",
    "agriculture": "Agriculture",
    "agri": "Agriculture",
}


def resolve_subject_name(raw_subject: str, known_subjects: Optional[list[str]] = None) -> str:
    """Resolve user/URL subject string to canonical curriculum subject name."""
    cleaned = str(raw_subject or "").strip().replace("-", " ").replace("_", " ")
    lower = " ".join(cleaned.lower().split())
    if lower in SUBJECT_ALIASES:
        return SUBJECT_ALIASES[lower]
    if known_subjects:
        for candidate in known_subjects:
            if candidate and candidate.lower() == lower:
                return candidate
        for candidate in known_subjects:
            if candidate and lower in candidate.lower():
                return candidate
    return cleaned.title() if cleaned else ""


def sanitize_question_for_student(question: Question) -> dict[str, Any]:
    """Serialize a Question without exposing correct_answer, is_correct, or explanations."""
    options = []
    for opt in question.options or []:
        if isinstance(opt, dict):
            options.append(
                {
                    k: v
                    for k, v in opt.items()
                    if k.lower() not in {"answer", "correct", "correct_answer", "explanation", "is_correct"}
                }
            )
        else:
            options.append(opt)
    return {
        "id": question.id,
        "quiz_id": question.quiz_id,
        "question_type": question.question_type,
        "question_text": question.question_text,
        "options": options,
        "marks": float(question.marks or 1.0),
        "difficulty": question.difficulty or "medium",
        "grade_level": question.grade_level,
        "subject": question.subject,
    }


def list_subjects_summary(db: Session) -> list[dict[str, Any]]:
    """Aggregate all curriculum subjects with active exam and question counts."""
    quizzes = (
        db.query(Quiz)
        .filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None), Quiz.subject.isnot(None))
        .all()
    )
    courses = (
        db.query(Course)
        .filter(Course.is_published.is_(True), Course.deleted_at.is_(None), Course.subject.isnot(None))
        .all()
    )

    q_counts_by_quiz = dict(
        db.query(Question.quiz_id, func.count(Question.id))
        .filter(Question.is_active.is_(True), Question.deleted_at.is_(None))
        .group_by(Question.quiz_id)
        .all()
    )

    subjects_map: dict[str, dict[str, Any]] = {}

    def _ensure(subj: str) -> dict[str, Any]:
        if subj not in subjects_map:
            subjects_map[subj] = {
                "subject": subj,
                "exam_count": 0,
                "course_count": 0,
                "total_questions": 0,
                "max_exam_questions": 0,
                "has_60_question_exam": False,
                "comprehensive_exam_id": None,
                "comprehensive_exam_slug": None,
                "grade_levels": set(),
            }
        return subjects_map[subj]

    for quiz in quizzes:
        subj = str(quiz.subject).strip()
        if not subj:
            continue
        entry = _ensure(subj)
        entry["exam_count"] += 1
        qc = int(q_counts_by_quiz.get(quiz.id, 0) or 0)
        entry["total_questions"] += qc
        if qc > entry["max_exam_questions"]:
            entry["max_exam_questions"] = qc
            entry["comprehensive_exam_id"] = quiz.id
            entry["comprehensive_exam_slug"] = quiz.slug
        if qc >= 60:
            entry["has_60_question_exam"] = True
        if quiz.grade_level:
            entry["grade_levels"].add(quiz.grade_level)

    for course in courses:
        subj = str(course.subject).strip()
        if not subj:
            continue
        entry = _ensure(subj)
        entry["course_count"] += 1
        if course.grade_level:
            entry["grade_levels"].add(course.grade_level)

    result = []
    for subj in sorted(subjects_map.keys()):
        item = subjects_map[subj]
        result.append(
            {
                **item,
                "grade_levels": sorted(item["grade_levels"]),
            }
        )
    return result


def get_randomized_subject_exam(
    db: Session,
    raw_subject: str,
    limit: int = 60,
    seed: Optional[int] = None,
) -> dict[str, Any]:
    """Return a randomized up-to-60-question exam for a subject with answer keys hidden."""
    known_subjects = [
        row[0]
        for row in db.query(Quiz.subject)
        .filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None), Quiz.subject.isnot(None))
        .distinct()
        .all()
    ]
    subject_name = resolve_subject_name(raw_subject, known_subjects)

    matching_quizzes = (
        db.query(Quiz)
        .filter(
            Quiz.is_published.is_(True),
            Quiz.deleted_at.is_(None),
            func.lower(Quiz.subject) == subject_name.lower(),
        )
        .all()
    )
    if not matching_quizzes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No published exams found for subject '{raw_subject}'.",
        )

    # Pick the largest exam (preferring comprehensive 60-question bank) as the primary quiz container
    best_quiz: Optional[Quiz] = None
    best_questions: list[Question] = []
    pooled_questions: list[Question] = []
    seen_texts: set[str] = set()

    for quiz in matching_quizzes:
        q_list = (
            db.query(Question)
            .filter(
                Question.quiz_id == quiz.id,
                Question.is_active.is_(True),
                Question.deleted_at.is_(None),
            )
            .order_by(Question.display_order, Question.id)
            .all()
        )
        if len(q_list) > len(best_questions):
            best_quiz = quiz
            best_questions = q_list
        for q in q_list:
            norm = (q.question_text or "").strip().lower()
            if norm not in seen_texts:
                seen_texts.add(norm)
                pooled_questions.append(q)

    selected_quiz = best_quiz or matching_quizzes[0]
    pool = list(best_questions) if len(best_questions) >= limit else pooled_questions
    if not pool:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Subject '{subject_name}' currently has no active questions.",
        )

    rng = random.Random(seed) if seed is not None else random.Random()
    if len(pool) >= limit:
        chosen = rng.sample(pool, limit)
    else:
        chosen = list(pool)
        rng.shuffle(chosen)

    return {
        "quiz_id": selected_quiz.id,
        "slug": selected_quiz.slug,
        "title": selected_quiz.title,
        "subject": selected_quiz.subject or subject_name,
        "grade_level": selected_quiz.grade_level,
        "difficulty": selected_quiz.difficulty,
        "time_limit_minutes": selected_quiz.time_limit_minutes or 60,
        "total_questions": len(chosen),
        "randomized": True,
        "questions": [sanitize_question_for_student(q) for q in chosen],
    }


def _parse_answers_payload(raw_answers: Any) -> dict[str, Any]:
    if isinstance(raw_answers, dict):
        return {str(k): v for k, v in raw_answers.items()}
    if isinstance(raw_answers, list):
        if any(not isinstance(item, dict) or item.get("question_id") is None for item in raw_answers):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Each answer entry must include question_id and answer.",
            )
        return {str(item["question_id"]): item.get("answer") for item in raw_answers}
    raise HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        detail="'answers' must be an object mapping question_id -> answer or a list of answer items.",
    )


def grade_and_save_submission(
    db: Session,
    user_id: int,
    payload: dict[str, Any],
) -> dict[str, Any]:
    """Validate answers, grade against stored questions, persist QuizAttempt & StudentAnswer rows."""
    raw_answers = payload.get("answers")
    if raw_answers is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="'answers' field is required.",
        )
    answer_map = _parse_answers_payload(raw_answers)

    raw_time = payload.get("time_spent_seconds", payload.get("time_taken", 0))
    try:
        time_spent_seconds = int(raw_time or 0)
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="time_spent_seconds must be a non-negative integer.",
        )
    if time_spent_seconds < 0 or time_spent_seconds > 86400:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="time_spent_seconds must be between 0 and 86400.",
        )

    attempt_id = payload.get("attempt_id")
    quiz: Optional[Quiz] = None
    attempt: Optional[QuizAttempt] = None
    questions: list[Question] = []

    if attempt_id is not None:
        attempt = db.get(QuizAttempt, int(attempt_id))
        if attempt is None or attempt.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam attempt not found.")
        if attempt.status != "in_progress":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This exam attempt has already been submitted.",
            )
        quiz = db.get(Quiz, attempt.quiz_id)
        if quiz is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")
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
        valid_ids = {str(q.id) for q in questions}
        if set(answer_map) - valid_ids:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Answer references a question outside this exam.",
            )
    else:
        quiz_id = payload.get("quiz_id")
        raw_subject = payload.get("subject")
        if quiz_id is not None:
            quiz = db.get(Quiz, int(quiz_id))
            if quiz is None or quiz.deleted_at is not None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found.")
        elif raw_subject:
            resolved = resolve_subject_name(str(raw_subject))
            matching = (
                db.query(Quiz)
                .filter(
                    Quiz.is_published.is_(True),
                    Quiz.deleted_at.is_(None),
                    func.lower(Quiz.subject) == resolved.lower(),
                )
                .all()
            )
            if not matching:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"No exam found for subject '{raw_subject}'.",
                )
            # Choose the quiz with the highest question count (e.g., 60Q exam)
            best_q_cnt = -1
            for cand in matching:
                cnt = db.query(Question.id).filter(Question.quiz_id == cand.id, Question.is_active.is_(True)).count()
                if cnt > best_q_cnt:
                    best_q_cnt = cnt
                    quiz = cand
        elif answer_map:
            first_qid = next(iter(answer_map.keys()))
            try:
                first_q = db.get(Question, int(first_qid))
            except (TypeError, ValueError):
                first_q = None
            if first_q and first_q.quiz_id:
                quiz = db.get(Quiz, first_q.quiz_id)

        if quiz is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Provide quiz_id, subject, or valid question IDs in answers.",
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
        # If answers reference questions across the same subject, load those exact question rows safely
        valid_ids = {str(q.id) for q in questions}
        extra_ids = set(answer_map) - valid_ids
        if extra_ids:
            try:
                numeric_extra = [int(qid) for qid in extra_ids]
            except ValueError:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail="Invalid question ID format in answers.",
                )
            extra_rows = db.query(Question).filter(Question.id.in_(numeric_extra)).all()
            if len(extra_rows) != len(numeric_extra):
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail="One or more question IDs do not exist.",
                )
            questions = extra_rows

        attempt_num = (
            db.query(QuizAttempt)
            .filter(QuizAttempt.quiz_id == quiz.id, QuizAttempt.user_id == user_id)
            .count()
            + 1
        )
        attempt = QuizAttempt(
            quiz_id=quiz.id,
            user_id=user_id,
            attempt_number=attempt_num,
            status="in_progress",
            started_at=datetime.now(timezone.utc),
            total_marks=sum(float(q.marks or 1.0) for q in questions),
        )
        db.add(attempt)
        db.flush()

    correct_count = 0
    incorrect_count = 0
    unanswered_count = 0
    marks_obtained = 0.0
    total_marks = sum(float(q.marks or 1.0) for q in questions) or 1.0
    breakdown: list[dict[str, Any]] = []

    for q in questions:
        student_val = answer_map.get(str(q.id))
        answered = student_val is not None and student_val != ""
        if not answered:
            unanswered_count += 1
            is_correct = False
            earned = 0.0
        else:
            earned, is_correct = exam_service.calculate_question_marks(q, student_val)
            if is_correct:
                correct_count += 1
            else:
                incorrect_count += 1

        marks_obtained += max(0.0, float(earned))
        db.add(
            StudentAnswer(
                attempt_id=attempt.id,
                question_id=q.id,
                user_id=user_id,
                answer_value=student_val,
                answer_text=student_val if isinstance(student_val, str) else None,
                is_answered=answered,
                is_correct=is_correct,
                marks_allocated=float(q.marks or 1.0),
                marks_obtained=float(earned),
                auto_feedback=q.explanation,
                graded_at=datetime.now(timezone.utc),
            )
        )
        breakdown.append(
            {
                "id": q.id,
                "question_id": q.id,
                "question_text": q.question_text,
                "student_answer": student_val,
                "correct_answer": q.correct_answer,
                "is_correct": is_correct,
                "marks_obtained": float(earned),
                "explanation": q.explanation or f"Correct answer is {q.correct_answer}.",
            }
        )

    score_percent = round((marks_obtained / total_marks) * 100.0, 2)
    now_ts = datetime.now(timezone.utc)
    attempt.status = "completed"
    attempt.submitted_at = now_ts
    attempt.graded_at = now_ts
    attempt.time_spent_seconds = time_spent_seconds
    attempt.total_marks = total_marks
    attempt.marks_obtained = round(marks_obtained, 2)
    attempt.score_percent = score_percent
    attempt.is_passed = score_percent >= float(quiz.passing_score_percent or 60.0)
    attempt.correct_count = correct_count
    attempt.incorrect_count = incorrect_count
    attempt.unanswered_count = unanswered_count
    attempt.overall_feedback = (
        f"Congratulations! You passed {quiz.title} with {score_percent}%."
        if attempt.is_passed
        else f"You scored {score_percent}% on {quiz.title}. Review the missed explanations and retry."
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "quiz_id": quiz.id,
        "quiz_title": quiz.title,
        "subject": quiz.subject,
        "grade_level": quiz.grade_level,
        "score": round(marks_obtained, 2),
        "total_marks": round(total_marks, 2),
        "percentage": score_percent,
        "score_percent": score_percent,
        "is_passed": attempt.is_passed,
        "correct_count": correct_count,
        "incorrect_count": incorrect_count,
        "unanswered_count": unanswered_count,
        "total_questions": len(questions),
        "time_taken": time_spent_seconds,
        "time_spent_seconds": time_spent_seconds,
        "timestamp": now_ts.isoformat(),
        "overall_feedback": attempt.overall_feedback,
        "breakdown": breakdown,
        "review": breakdown,
    }


def explain_question_or_concept(db: Session, payload: dict[str, Any]) -> dict[str, Any]:
    """Generate a step-by-step explanation for an exam question or curriculum concept."""
    question_id = payload.get("question_id")
    question_text = str(payload.get("question_text") or "").strip()
    concept = str(payload.get("concept") or payload.get("topic") or "").strip()
    subject = payload.get("subject")
    grade_level = payload.get("grade_level")
    student_answer = payload.get("student_answer")
    correct_answer = payload.get("correct_answer")
    language = str(payload.get("language") or "en")

    db_question: Optional[Question] = None
    if question_id is not None:
        try:
            db_question = db.get(Question, int(question_id))
        except (TypeError, ValueError):
            db_question = None
        if db_question is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Question {question_id} not found.",
            )
        question_text = db_question.question_text
        subject = subject or db_question.subject
        grade_level = grade_level or db_question.grade_level
        correct_answer = correct_answer or db_question.correct_answer

    if not question_text and not concept:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Provide question_id, question_text, or concept/topic to explain.",
        )

    if question_text:
        prompt = (
            f"A {grade_level or 'secondary'} Ethiopian student needs a clear step-by-step explanation.\n"
            f"Subject: {subject or 'General'}\n"
            f"Question: {question_text}\n"
            f"Student's selected answer: {student_answer or 'Not provided'}\n"
            f"Correct answer key: {correct_answer or 'Determine carefully'}\n"
            "Explain step by step why the correct answer holds and clarify any misconception."
        )
        ai_text = gemini_client.generate_content(prompt, system_instruction=SYSTEM_PROMPT_ETHIOPIAN_TUTOR)
        if not ai_text:
            base_exp = (db_question.explanation if db_question else None) or (
                "Apply the fundamental principle of this topic and eliminate choices that contradict it."
            )
            correct_label = str(correct_answer or "").strip()
            if db_question and db_question.options and correct_label:
                for opt in db_question.options:
                    if isinstance(opt, dict) and str(opt.get("id")) == correct_label:
                        correct_label = f"{correct_label.upper()} ({opt.get('text') or opt.get('label')})"
                        break
            lines = [
                f"**Step-by-Step Review ({subject or 'Curriculum'})**",
                f"1. **Question:** {question_text}",
            ]
            if student_answer is not None and str(student_answer) != "":
                lines.append(f"2. **Your Answer:** {student_answer}")
            if correct_label:
                lines.append(f"3. **Correct Answer:** {correct_label}")
            lines.append(f"4. **Reasoning & Concept:** {base_exp}")
            lines.append(
                f"5. **Study Tip:** Practice similar {subject or 'curriculum'} questions and verify units/definitions before selecting."
            )
            ai_text = "\n".join(lines)

        return {
            "question_id": db_question.id if db_question else question_id,
            "question_text": question_text,
            "subject": subject,
            "grade_level": grade_level,
            "correct_answer": correct_answer,
            "explanation": ai_text,
            "source": "gemini" if gemini_client.is_configured else "eduai-curriculum-engine",
            "model": gemini_client.model if gemini_client.is_configured else "eduai-tutor-v1",
        }

    return gemini_client.explain_concept(
        concept=concept,
        subject=subject,
        grade_level=grade_level,
        language=language,
    )


def generate_student_study_plan(
    db: Session,
    user_id: int,
    payload: dict[str, Any],
) -> dict[str, Any]:
    """Analyze a student's recent exam scores and generate prioritized study recommendations."""
    recent_rows = (
        db.query(QuizAttempt, Quiz)
        .join(Quiz, Quiz.id == QuizAttempt.quiz_id)
        .filter(QuizAttempt.user_id == user_id, QuizAttempt.status == "completed")
        .order_by(QuizAttempt.created_at.desc())
        .limit(20)
        .all()
    )

    subject_stats: dict[str, list[float]] = {}
    for attempt, quiz in recent_rows:
        subj = (quiz.subject or "General").strip()
        subject_stats.setdefault(subj, []).append(float(attempt.score_percent or 0.0))

    # Allow optional caller-supplied scores to augment analytics
    supplied_scores = payload.get("recent_scores")
    if isinstance(supplied_scores, dict):
        for subj, score_val in supplied_scores.items():
            try:
                subject_stats.setdefault(str(subj), []).append(float(score_val))
            except (TypeError, ValueError):
                pass
    elif isinstance(supplied_scores, list):
        for item in supplied_scores:
            if isinstance(item, dict) and item.get("subject") is not None:
                try:
                    subject_stats.setdefault(str(item["subject"]), []).append(
                        float(item.get("score_percent", item.get("score", 0)))
                    )
                except (TypeError, ValueError):
                    pass

    weekly_hours = max(2, min(50, int(payload.get("weekly_hours", 12) or 12)))
    target_grade = str(payload.get("target_grade") or "Grade 12 EUEE")

    subject_breakdown = []
    weak_topics: list[str] = []
    strong_topics: list[str] = []
    for subj, scores in sorted(subject_stats.items()):
        avg = round(sum(scores) / len(scores), 1)
        status_label = "needs_focus" if avg < 70.0 else "strong"
        if avg < 70.0:
            weak_topics.append(subj)
        else:
            strong_topics.append(subj)
        subject_breakdown.append(
            {
                "subject": subj,
                "average_score": avg,
                "attempts": len(scores),
                "priority": "high" if avg < 55.0 else ("medium" if avg < 70.0 else "maintenance"),
                "status": status_label,
            }
        )

    if not subject_breakdown:
        weak_topics = ["Mathematics", "Physics", "English"]

    subject_breakdown.sort(key=lambda item: item["average_score"])

    recommendations = []
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    focus_subjects = weak_topics + [s for s in strong_topics if s not in weak_topics]
    for idx, subj in enumerate(focus_subjects[:6]):
        day = days[idx % len(days)]
        is_weak = subj in weak_topics
        hours = round(weekly_hours * (0.22 if is_weak else 0.12), 1)
        recommendations.append(
            {
                "day": day,
                "subject": subj,
                "focus": f"Revise core concepts & attempt 20 {subj} timed questions"
                if is_weak
                else f"Maintain mastery with 1 mixed {subj} mock set",
                "recommended_hours": hours,
                "priority": "High Priority" if is_weak else "Maintenance",
            }
        )

    prompt = (
        f"Create a concise study plan for an Ethiopian {target_grade} student studying {weekly_hours} hrs/week.\n"
        f"Weak subjects (<70%): {weak_topics or ['None yet']}\n"
        f"Strong subjects: {strong_topics or ['Building baseline']}\n"
        "Give 4 concise actionable recommendations."
    )
    ai_guidance = gemini_client.generate_content(prompt, system_instruction=SYSTEM_PROMPT_ETHIOPIAN_TUTOR)
    if not ai_guidance:
        focus_str = ", ".join(weak_topics[:3]) if weak_topics else "your core subjects"
        ai_guidance = (
            f"Based on your recent exam history, prioritize {focus_str} during your {weekly_hours}-hour weekly plan. "
            f"Review missed explanations in the 60-question subject mocks and re-test within 48 hours to lock in concepts."
        )

    return {
        "student_id": user_id,
        "target_grade": target_grade,
        "weekly_hours": weekly_hours,
        "exams_analyzed": len(recent_rows),
        "weak_subjects": weak_topics,
        "strong_subjects": strong_topics,
        "subject_breakdown": subject_breakdown,
        "recommended_schedule": recommendations,
        "ai_guidance": ai_guidance,
        "model": gemini_client.model if gemini_client.is_configured else "eduai-analytics-v1",
    }


def get_subject_study_notes(db: Session, raw_subject: str) -> dict[str, Any]:
    """Serve structured Ethiopian curriculum study notes and lesson summaries for a subject."""
    known_subjects = [
        row[0]
        for row in db.query(Course.subject)
        .filter(Course.is_published.is_(True), Course.deleted_at.is_(None), Course.subject.isnot(None))
        .distinct()
        .all()
    ]
    exam_subjects = [
        row[0]
        for row in db.query(Quiz.subject)
        .filter(Quiz.is_published.is_(True), Quiz.deleted_at.is_(None), Quiz.subject.isnot(None))
        .distinct()
        .all()
    ]
    all_known = list(set(known_subjects + exam_subjects))
    subject_name = resolve_subject_name(raw_subject, all_known)

    courses = (
        db.query(Course)
        .filter(
            Course.is_published.is_(True),
            Course.deleted_at.is_(None),
            func.lower(Course.subject) == subject_name.lower(),
        )
        .order_by(Course.grade_level, Course.id)
        .all()
    )

    if not courses:
        quiz_exists = (
            db.query(Quiz)
            .filter(Quiz.is_published.is_(True), func.lower(Quiz.subject) == subject_name.lower())
            .first()
        )
        if not quiz_exists:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Study notes not found for subject '{raw_subject}'.",
            )
        return {
            "subject": quiz_exists.subject or subject_name,
            "total_courses": 0,
            "total_units": 1,
            "units": [
                {
                    "course_title": quiz_exists.title,
                    "grade_level": quiz_exists.grade_level,
                    "summary": quiz_exists.description,
                    "lessons": [
                        {
                            "title": f"Core Exam Preparation for {quiz_exists.subject}",
                            "summary": quiz_exists.description or "Review core national curriculum concepts and try the 60-question assessment.",
                            "duration_minutes": 45,
                        }
                    ],
                }
            ],
        }

    units = []
    total_lessons = 0
    for course in courses:
        lessons = (
            db.query(Lesson)
            .filter(Lesson.course_id == course.id, Lesson.is_published.is_(True))
            .order_by(Lesson.lesson_order, Lesson.id)
            .all()
        )
        lesson_items = [
            {
                "lesson_id": l.id,
                "order": l.lesson_order,
                "title": l.title,
                "summary": l.content_text or l.description or "",
                "structured_notes": (
                    (l.additional_metadata or {}).get("structured_notes")
                    if isinstance(l.additional_metadata, dict)
                    and isinstance((l.additional_metadata or {}).get("structured_notes"), dict)
                    else get_structured_notes_for_lesson(
                        title=l.title or "",
                        subject=course.subject or subject_name,
                        grade_level=course.grade_level or "Grade 10",
                        raw_text=l.content_text or "",
                    )
                ),
                "duration_minutes": l.duration_minutes or 35,
            }
            for l in lessons
        ]
        total_lessons += len(lesson_items)
        units.append(
            {
                "course_id": course.id,
                "course_title": course.title,
                "grade_level": course.grade_level,
                "summary": course.description or course.short_description,
                "learning_objectives": course.learning_objectives or [],
                "lessons": lesson_items,
            }
        )

    return {
        "subject": courses[0].subject or subject_name,
        "total_courses": len(units),
        "total_units": total_lessons,
        "units": units,
    }
