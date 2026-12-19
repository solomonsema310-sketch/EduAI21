from __future__ import annotations
import re
import json
from typing import Optional, Any
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from database.repositories import BaseRepository
from models.quiz import Quiz, Question, QuizAttempt, StudentAnswer
from utils.validators import (
    validate_string_length, validate_positive_int,
    validate_grade_level, validate_question_type,
)
from utils.constants import (
    DIFFICULTY_EASY, DIFFICULTY_MEDIUM, DIFFICULTY_HARD,
    QUESTION_TYPES,
    STATUS_ACTIVE, STATUS_IN_PROGRESS, STATUS_COMPLETED,
)


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _extract_words(text: Any) -> set[str]:
    return set(re.findall(r"\w+", str(text or "").lower()))


class ExamService:
    def __init__(self):
        self.quiz_repo = BaseRepository(Quiz)
        self.question_repo = BaseRepository(Question)
        self.attempt_repo = BaseRepository(QuizAttempt)
        self.student_answer_repo = BaseRepository(StudentAnswer)

    def create_quiz(
        self,
        db: Session,
        title: str,
        course_id: Optional[int] = None,
        lesson_id: Optional[int] = None,
        created_by: Optional[int] = None,
        description: Optional[str] = None,
        subject: Optional[str] = None,
        topic: Optional[str] = None,
        grade_level: Optional[str] = None,
        difficulty: str = DIFFICULTY_MEDIUM,
        time_limit_minutes: Optional[int] = None,
        passing_percent: float = 50.0,
        total_marks: float = 100.0,
        is_published: bool = False,
        shuffle_questions: bool = False,
        show_correct_answers: bool = True,
        max_attempts: int = 3,
        tags: Optional[list] = None,
    ) -> Quiz:
        validate_string_length(title, "title", min_length=2, max_length=300)
        if grade_level:
            validate_grade_level(grade_level)
        if time_limit_minutes is not None:
            validate_positive_int(time_limit_minutes, "time_limit_minutes", allow_zero=True)
        slug_base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "quiz"
        slug = f"{slug_base}-{int(_utcnow().timestamp() * 1000)}"
        quiz = Quiz(
            title=title,
            slug=slug,
            course_id=course_id,
            lesson_id=lesson_id,
            teacher_id=created_by,
            description=description,
            subject=subject,
            topics=[topic] if topic else [],
            grade_level=grade_level,
            difficulty=difficulty,
            time_limit_minutes=time_limit_minutes,
            passing_score_percent=float(passing_percent or 50.0),
            is_published=is_published,
            published_at=_utcnow() if is_published else None,
            shuffle_questions=shuffle_questions,
            show_correct_answers=show_correct_answers,
            show_explanations=True,
            max_attempts=max_attempts,
            tags=tags or [],
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(quiz)
        db.commit()
        db.refresh(quiz)
        return quiz

    def get_quiz(self, db: Session, quiz_id: int) -> Optional[Quiz]:
        return self.quiz_repo.get_by_id(db, quiz_id)

    def get_all_quizzes(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 50,
        course_id: Optional[int] = None,
        lesson_id: Optional[int] = None,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        difficulty: Optional[str] = None,
        is_published: Optional[bool] = None,
        created_by: Optional[int] = None,
    ) -> dict:
        filters: dict[str, Any] = {}
        if course_id is not None:
            filters["course_id"] = course_id
        if lesson_id is not None:
            filters["lesson_id"] = lesson_id
        if subject is not None:
            filters["subject"] = subject
        if grade_level is not None:
            filters["grade_level"] = grade_level
        if difficulty is not None:
            filters["difficulty"] = difficulty
        if is_published is not None:
            filters["is_published"] = is_published
        if created_by is not None:
            filters["created_by"] = created_by
        return self.quiz_repo.paginate(
            db, page, page_size, filters=filters,
            order_by="created_at", order="desc",
        )

    def add_question(
        self,
        db: Session,
        quiz_id: int,
        question_type: str,
        question_text: str,
        correct_answer: Any = None,
        options: Optional[list] = None,
        acceptable_answers: Optional[list] = None,
        difficulty: str = DIFFICULTY_MEDIUM,
        subject: Optional[str] = None,
        topic: Optional[str] = None,
        grade_level: Optional[str] = None,
        bloom_taxonomy_level: Optional[str] = None,
        question_html: Optional[str] = None,
        image_url: Optional[str] = None,
        audio_url: Optional[str] = None,
        explanation: Optional[str] = None,
        hints: Optional[list] = None,
        marks: float = 1.0,
        negative_marks: float = 0.0,
        is_partial_credit: bool = False,
        display_order: int = 0,
        is_active: bool = True,
    ) -> Question:
        question_type = validate_question_type(question_type)
        validate_string_length(question_text, "question_text", min_length=1, max_length=10000)
        quiz = self.quiz_repo.get_by_id(db, quiz_id)
        if not quiz:
            raise ValueError(f"Quiz {quiz_id} not found")
        question = Question(
            quiz_id=quiz_id,
            question_type=question_type,
            question_text=question_text,
            question_html=question_html,
            image_url=image_url,
            audio_url=audio_url,
            options=options or [],
            correct_answer=correct_answer,
            acceptable_answers=acceptable_answers or [],
            explanation=explanation,
            hints=hints or [],
            marks=float(marks or 1.0),
            negative_marks=float(negative_marks or 0.0),
            is_partial_credit_allowed=is_partial_credit,
            display_order=display_order,
            difficulty=difficulty,
            subject=subject,
            topic=topic,
            grade_level=grade_level,
            bloom_taxonomy_level=bloom_taxonomy_level,
            is_active=is_active,
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(question)
        quiz.updated_at = _utcnow()
        db.add(quiz)
        db.commit()
        db.refresh(question)
        return question

    def get_question(self, db: Session, question_id: int) -> Optional[Question]:
        return self.question_repo.get_by_id(db, question_id)

    def get_quiz_questions(self, db: Session, quiz_id: int) -> list:
        questions = self.question_repo.get_all_by_field(db, "quiz_id", quiz_id)
        questions = [q for q in questions if getattr(q, "is_active", True)]
        questions.sort(key=lambda x: getattr(x, "display_order", 0))
        return questions

    def is_answer_correct(
        self,
        question: Question,
        student_answer: Any,
        question_text: Optional[str] = None,
        question_type: Optional[str] = None,
        correct_answer: Any = None,
        **kwargs: Any,
    ) -> bool:
        qtype = question_type or getattr(question, "question_type", "short_answer")
        correct = correct_answer if correct_answer is not None else getattr(question, "correct_answer", None)
        if student_answer is None:
            return False
        if qtype in ("multiple_choice", "single_choice", "true_false"):
            student_norm = str(student_answer).strip().lower()
            correct_norm = str(correct).strip().lower()
            result = student_norm == correct_norm
            return bool(result)
        if qtype == "multiple_select":
            try:
                if isinstance(student_answer, (list, tuple, set)):
                    student_set = {str(x).strip().lower() for x in student_answer}
                else:
                    student_set = {str(student_answer).strip().lower()}
                if isinstance(correct, (list, tuple, set)):
                    correct_set = {str(x).strip().lower() for x in correct}
                else:
                    correct_set = {str(correct).strip().lower()}
                return student_set == correct_set
            except Exception:
                return False
        if qtype in ("short_answer", "fill_in_the_blank"):
            acceptable = getattr(question, "acceptable_answers", None) or []
            if not isinstance(acceptable, list):
                acceptable = [str(acceptable)] if acceptable else []
            all_corrects = [correct, *acceptable] if correct not in (None, []) else acceptable
            student_norm = re.sub(r"\s+", " ", str(student_answer).strip().lower())
            for ac in all_corrects:
                ac_norm = re.sub(r"\s+", " ", str(ac).strip().lower())
                if student_norm == ac_norm:
                    return True
            student_words = _extract_words(student_answer)
            for ac in all_corrects:
                correct_words = _extract_words(ac)
                if correct_words and student_words >= correct_words:
                    return True
            return False
        if qtype == "essay":
            if correct is None:
                return True
            student_words = _extract_words(student_answer)
            correct_words = _extract_words(correct)
            if not correct_words:
                return True
            if not student_words:
                return False
            overlap = student_words & correct_words
            ratio = len(overlap) / len(correct_words)
            return bool(ratio >= 0.5)
        if qtype == "matching":
            try:
                if isinstance(student_answer, dict) and isinstance(correct, dict):
                    return {str(k).strip(): str(v).strip() for k, v in student_answer.items()} == {
                        str(k).strip(): str(v).strip() for k, v in correct.items()
                    }
            except Exception:
                return False
        if qtype == "ordering":
            try:
                if isinstance(student_answer, (list, tuple)) and isinstance(correct, (list, tuple)):
                    return [str(x).strip() for x in student_answer] == [str(x).strip() for x in correct]
            except Exception:
                return False
        return str(student_answer).strip().lower() == str(correct).strip().lower()

    def calculate_question_marks(
        self,
        question: Question,
        student_answer: Any,
    ) -> tuple[float, bool]:
        marks = float(getattr(question, "marks", 1.0) or 0.0)
        negative = float(getattr(question, "negative_marks", 0.0) or 0.0)
        is_correct = self.is_answer_correct(question, student_answer)
        if is_correct:
            return marks, True
        if student_answer is None or (isinstance(student_answer, str) and not student_answer.strip()):
            return 0.0, False
        qtype = getattr(question, "question_type", "short_answer")
        partial_credit = bool(getattr(question, "is_partial_credit", False))
        if qtype == "essay" and partial_credit:
            correct = getattr(question, "correct_answer", None)
            if correct:
                student_words = _extract_words(student_answer)
                correct_words = _extract_words(correct)
                if correct_words and student_words:
                    overlap = student_words & correct_words
                    ratio = len(overlap) / len(correct_words)
                    if ratio >= 0.5:
                        return round(ratio * marks, 2), True if ratio >= 0.5 else False
        if negative > 0:
            return -negative, False
        return 0.0, False

    def start_attempt(
        self,
        db: Session,
        quiz_id: int,
        user_id: int,
        enrollment_id: Optional[int] = None,
    ) -> QuizAttempt:
        quiz = self.quiz_repo.get_by_id(db, quiz_id)
        if not quiz:
            raise ValueError(f"Quiz {quiz_id} not found")
        existing = db.query(QuizAttempt).filter(
            QuizAttempt.quiz_id == quiz_id, QuizAttempt.user_id == user_id,
        ).all()
        attempt_number = len(existing) + 1
        max_attempts = int(getattr(quiz, "max_attempts", 3) or 3)
        if attempt_number > max_attempts:
            raise ValueError(f"Maximum attempts ({max_attempts}) reached")
        total_marks = float(getattr(quiz, "total_marks", 0.0) or 0.0)
        time_limit = getattr(quiz, "time_limit_minutes", None)
        now = _utcnow()
        attempt = QuizAttempt(
            quiz_id=quiz_id,
            user_id=user_id,
            enrollment_id=enrollment_id,
            attempt_number=attempt_number,
            status=STATUS_IN_PROGRESS,
            started_at=now,
            time_limit_minutes=time_limit,
            total_marks=total_marks,
            marks_obtained=0.0,
            score_percent=0.0,
            correct_count=0,
            incorrect_count=0,
            unanswered_count=0,
            partially_correct_count=0,
        )
        db.add(attempt)
        db.commit()
        db.refresh(attempt)
        return attempt

    def submit_answer(
        self,
        db: Session,
        attempt_id: int,
        question_id: int,
        user_id: int,
        answer_value: Any = None,
        answer_text: Optional[str] = None,
        selected_option_ids: Optional[list] = None,
    ) -> StudentAnswer:
        attempt = self.attempt_repo.get_by_id(db, attempt_id)
        if not attempt:
            raise ValueError(f"Attempt {attempt_id} not found")
        question = self.question_repo.get_by_id(db, question_id)
        if not question:
            raise ValueError(f"Question {question_id} not found")
        if getattr(attempt, "status", "") == STATUS_COMPLETED:
            raise ValueError("Attempt already submitted")
        marks_allocated = float(getattr(question, "marks", 0.0) or 0.0)
        is_answered = (
            answer_value is not None
            or (answer_text is not None and answer_text.strip())
            or (selected_option_ids is not None and len(selected_option_ids) > 0)
        )
        is_correct = False
        is_partially_correct = False
        marks_obtained = 0.0
        auto_feedback = None
        if is_answered:
            student_ans = answer_value if answer_value is not None else (selected_option_ids if selected_option_ids is not None else answer_text)
            marks_obtained, is_correct = self.calculate_question_marks(question, student_ans)
            if marks_obtained > 0 and not is_correct:
                is_partially_correct = True
            explanation = getattr(question, "explanation", None)
            if explanation:
                auto_feedback = explanation
        existing = db.query(StudentAnswer).filter(
            StudentAnswer.attempt_id == attempt_id,
            StudentAnswer.question_id == question_id,
        ).first()
        now = _utcnow()
        if existing:
            existing.answer_value = answer_value
            existing.answer_text = answer_text
            existing.selected_option_ids = selected_option_ids
            existing.is_answered = is_answered
            existing.is_correct = is_correct
            existing.is_partially_correct = is_partially_correct
            existing.marks_allocated = marks_allocated
            existing.marks_obtained = marks_obtained
            existing.auto_feedback = auto_feedback
            existing.graded_at = now
            db.add(existing)
            student_answer = existing
        else:
            student_answer = StudentAnswer(
                attempt_id=attempt_id,
                question_id=question_id,
                user_id=user_id,
                answer_value=answer_value,
                answer_text=answer_text,
                selected_option_ids=selected_option_ids,
                is_answered=is_answered,
                is_correct=is_correct,
                is_partially_correct=is_partially_correct,
                marks_allocated=marks_allocated,
                marks_obtained=marks_obtained,
                auto_feedback=auto_feedback,
                graded_at=now,
            )
            db.add(student_answer)
        db.commit()
        db.refresh(student_answer)
        return student_answer

    def complete_attempt(
        self,
        db: Session,
        attempt_id: int,
        graded_by: Optional[int] = None,
    ) -> Optional[QuizAttempt]:
        attempt = self.attempt_repo.get_by_id(db, attempt_id)
        if not attempt:
            return None
        answers = db.query(StudentAnswer).filter(StudentAnswer.attempt_id == attempt_id).all()
        correct = 0
        incorrect = 0
        unanswered = 0
        partially_correct = 0
        total_obtained = 0.0
        total_allocated = 0.0
        for a in answers:
            marks_alloc = float(getattr(a, "marks_allocated", 0.0) or 0.0)
            marks_obt = float(getattr(a, "marks_obtained", 0.0) or 0.0)
            total_allocated += marks_alloc
            total_obtained += max(0.0, marks_obt)
            if not getattr(a, "is_answered", False):
                unanswered += 1
            elif getattr(a, "is_correct", False):
                correct += 1
            elif getattr(a, "is_partially_correct", False):
                partially_correct += 1
                incorrect += 1
            else:
                incorrect += 1
        quiz = self.quiz_repo.get_by_id(db, int(getattr(attempt, "quiz_id", 0) or 0))
        passing_percent = float(getattr(quiz, "passing_score_percent", getattr(quiz, "passing_percent", 50.0)) or 50.0)
        total_marks_quiz = float(getattr(quiz, "total_marks", 0.0) or 0.0)
        if total_marks_quiz <= 0:
            total_marks_quiz = float(getattr(attempt, "total_marks", 0.0) or 0.0) or (total_allocated if total_allocated > 0 else 100.0)
        attempt.total_marks = total_marks_quiz
        attempt.marks_obtained = round(total_obtained, 2)
        attempt.score_percent = round((total_obtained / total_marks_quiz) * 100.0, 2) if total_marks_quiz > 0 else 0.0
        attempt.is_passed = bool(attempt.score_percent >= passing_percent)
        attempt.correct_count = correct
        attempt.incorrect_count = incorrect
        attempt.unanswered_count = unanswered
        attempt.partially_correct_count = partially_correct
        attempt.status = STATUS_COMPLETED
        attempt.submitted_at = _utcnow()
        attempt.graded_at = _utcnow()
        attempt.graded_by = graded_by
        if attempt.is_passed:
            attempt.overall_feedback = f"Congratulations! You passed with {attempt.score_percent}%."
        else:
            attempt.overall_feedback = f"You scored {attempt.score_percent}%. The passing score is {passing_percent}%. Please review and try again."
        db.add(attempt)
        db.commit()
        db.refresh(attempt)
        return attempt

    def get_attempt(self, db: Session, attempt_id: int) -> Optional[QuizAttempt]:
        return self.attempt_repo.get_by_id(db, attempt_id)

    def get_user_attempts(
        self, db: Session, user_id: int, quiz_id: Optional[int] = None,
    ) -> list:
        filters: dict[str, Any] = {"user_id": user_id}
        if quiz_id is not None:
            filters["quiz_id"] = quiz_id
        return self.attempt_repo.get_all_by_field(db, "user_id", user_id)

    def get_course_grades(
        self,
        db: Session,
        course_id: int,
        limit: Optional[int] = None,
    ) -> list:
        quizzes = self.quiz_repo.get_all_by_field(db, "course_id", course_id)
        quiz_ids = [int(getattr(quiz, "id", 0) or 0) for quiz in quizzes]
        quiz_ids = [quiz_id for quiz_id in quiz_ids if quiz_id > 0]
        if not quiz_ids:
            return []

        attempts = (
            db.query(QuizAttempt)
            .filter(QuizAttempt.quiz_id.in_(quiz_ids))
            .filter(QuizAttempt.status == STATUS_COMPLETED)
            .order_by(QuizAttempt.graded_at.desc(), QuizAttempt.created_at.desc())
        )
        if limit is not None:
            attempts = attempts.limit(max(0, int(limit)))
        return list(attempts.all())

    def get_attempt_answers(self, db: Session, attempt_id: int) -> list:
        return db.query(StudentAnswer).filter(StudentAnswer.attempt_id == attempt_id).all()

    def update_quiz(
        self, db: Session, quiz_id: int, update_data: dict[str, Any],
    ) -> Optional[Quiz]:
        quiz = self.quiz_repo.get_by_id(db, quiz_id)
        if not quiz:
            return None
        safe = {}
        for k, v in update_data.items():
            if k in {"id", "created_at"}:
                continue
            safe[k] = v
        safe["updated_at"] = _utcnow()
        return self.quiz_repo.update(db, quiz, safe)

    def delete_quiz(self, db: Session, quiz_id: int) -> bool:
        result = self.quiz_repo.delete(db, quiz_id, soft_delete=True)
        return result is not None

    @staticmethod
    def sanitize_question(question: Question) -> dict[str, Any]:
        """Serialize a Question without exposing answers or explanations during an active test."""
        options = []
        for option in question.options or []:
            if isinstance(option, dict):
                options.append({
                    key: value
                    for key, value in option.items()
                    if key.lower() not in {"answer", "correct", "correct_answer", "explanation", "is_correct"}
                })
            else:
                options.append(option)
        return {
            "id": question.id,
            "question_type": question.question_type,
            "question_text": question.question_text,
            "options": options,
            "marks": float(question.marks or 0),
        }

    @staticmethod
    def format_explanation(question: Question) -> str:
        text = (question.explanation or "").strip()
        if text:
            return text
        correct = question.correct_answer
        if isinstance(correct, str) and correct.strip():
            return f"The correct option is {correct.strip().upper()}."
        if correct is not None:
            return f"The correct answer is {correct}."
        return "Review the relevant curriculum concept for this question."

    @staticmethod
    def get_flagged_question_ids(attempt: QuizAttempt) -> list[int]:
        meta = attempt.additional_metadata if isinstance(attempt.additional_metadata, dict) else {}
        raw = meta.get("flagged_question_ids") or []
        return [int(x) for x in raw if str(x).isdigit()]

    def create_exam_from_document(
        self,
        db: Session,
        filename: str,
        content: bytes,
        title: str = "Generated Exam",
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        count: int = 10,
        difficulty: str = "medium",
        is_published: bool = True,
        created_by: Optional[int] = None,
    ) -> dict[str, Any]:
        """Extract PDF/PPTX text via /tmp storage, generate MCQs with explanations, and persist quiz."""
        from services.content_service import content_service

        if count < 1 or count > 50:
            raise ValueError("Question count must be between 1 and 50.")
        if difficulty not in {"easy", "medium", "hard"}:
            raise ValueError("Difficulty must be easy, medium, or hard.")

        generated_bundle = content_service.generate_mcqs_from_upload(
            filename=filename,
            content=content,
            subject=subject,
            grade_level=grade_level,
            count=count,
            difficulty=difficulty,
        )
        questions = generated_bundle["questions"]
        if not questions:
            raise ValueError("Could not generate usable multiple-choice questions from the uploaded file.")

        slug_base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "generated-exam"
        slug = f"{slug_base}-{_utcnow().strftime('%Y%m%d%H%M%S')}-{int(created_by or 0)}"
        suffix_tag = "pdf" if (filename or "").lower().endswith(".pdf") else "pptx"
        quiz = Quiz(
            title=(title or "Generated Exam").strip()[:500] or "Generated Exam",
            slug=slug,
            description=f"Generated from {filename}.",
            instructions="Choose the best answer for each question.",
            quiz_type="generated",
            difficulty=difficulty,
            subject=subject,
            grade_level=grade_level,
            topics=[subject] if subject else [],
            tags=["generated", suffix_tag],
            passing_score_percent=50.0,
            max_attempts=3,
            shuffle_options=True,
            show_correct_answers=True,
            show_explanations=True,
            is_published=is_published,
            published_at=_utcnow() if is_published else None,
            additional_metadata={
                "source_filename": filename,
                "source_text_chars": generated_bundle["source_text_chars"],
            },
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(quiz)
        db.flush()

        for q in questions:
            db.add(
                Question(
                    quiz_id=quiz.id,
                    question_type="multiple_choice",
                    difficulty=difficulty,
                    subject=subject,
                    grade_level=grade_level,
                    question_text=q["question_text"],
                    options=q["options"],
                    correct_answer=q["correct_answer"],
                    acceptable_answers=[q["correct_answer"]],
                    explanation=q["explanation"],
                    marks=1.0,
                    display_order=q["display_order"],
                    created_by=created_by,
                    is_active=True,
                    additional_metadata={"source_filename": filename, "source_type": "uploaded_document"},
                )
            )
        db.commit()
        db.refresh(quiz)

        return {
            "quiz": quiz,
            "questions_generated": len(questions),
            "source_text_chars": generated_bundle["source_text_chars"],
        }

    def toggle_question_flag(
        self,
        db: Session,
        attempt_id: int,
        user_id: int,
        question_id: int,
        flagged: Optional[bool] = None,
    ) -> dict[str, Any]:
        """Flag or unflag a question for review inside an active attempt."""
        attempt = db.get(QuizAttempt, attempt_id)
        if attempt is None or attempt.user_id != user_id:
            raise LookupError("Exam attempt not found.")
        if attempt.status != STATUS_IN_PROGRESS:
            raise RuntimeError("This exam attempt has already been submitted.")

        question = (
            db.query(Question)
            .filter(
                Question.id == question_id,
                Question.quiz_id == attempt.quiz_id,
                Question.is_active.is_(True),
                Question.deleted_at.is_(None),
            )
            .first()
        )
        if question is None:
            raise LookupError("Question not found in this exam.")

        current_flags = self.get_flagged_question_ids(attempt)
        currently_flagged = question_id in current_flags
        next_state = (not currently_flagged) if flagged is None else bool(flagged)
        if next_state and not currently_flagged:
            current_flags.append(question_id)
        elif not next_state and currently_flagged:
            current_flags = [qid for qid in current_flags if qid != question_id]

        meta = dict(attempt.additional_metadata) if isinstance(attempt.additional_metadata, dict) else {}
        meta["flagged_question_ids"] = current_flags
        attempt.additional_metadata = meta
        attempt.updated_at = _utcnow()
        db.add(attempt)
        db.commit()
        db.refresh(attempt)
        return {
            "attempt_id": attempt.id,
            "question_id": question_id,
            "is_flagged": next_state,
            "flagged_question_ids": current_flags,
        }

    def get_single_question_for_attempt(
        self,
        db: Session,
        attempt_id: int,
        user_id: int,
        question_number: int = 1,
    ) -> dict[str, Any]:
        """Serve a single question (1-based) with flag/review metadata for single-question exam UI."""
        attempt = db.get(QuizAttempt, attempt_id)
        if attempt is None or attempt.user_id != user_id:
            raise LookupError("Exam attempt not found.")
        quiz = db.get(Quiz, attempt.quiz_id)
        if quiz is None:
            raise LookupError("Exam not found.")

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
            raise ValueError("This exam has no active questions.")

        total = len(questions)
        idx = max(0, min(total - 1, int(question_number) - 1))
        target = questions[idx]
        flagged_ids = self.get_flagged_question_ids(attempt)

        saved_answers = {
            ans.question_id: ans.answer_value
            for ans in db.query(StudentAnswer).filter(StudentAnswer.attempt_id == attempt.id).all()
            if ans.is_answered
        }

        return {
            "attempt_id": attempt.id,
            "quiz_id": quiz.id,
            "quiz_title": quiz.title,
            "question_number": idx + 1,
            "question_index": idx,
            "total_questions": total,
            "has_previous": idx > 0,
            "has_next": idx < total - 1,
            "question": self.sanitize_question(target),
            "is_flagged": target.id in flagged_ids,
            "flagged_question_ids": flagged_ids,
            "saved_answer": saved_answers.get(target.id),
            "answered_question_ids": sorted(saved_answers.keys()),
        }

    def check_question_answer(
        self,
        db: Session,
        attempt_id: int,
        user_id: int,
        question_id: int,
        answer_value: Any,
    ) -> dict[str, Any]:
        """Evaluate a single question during an attempt and return its answer and explanation."""
        attempt = db.get(QuizAttempt, attempt_id)
        if attempt is None or attempt.user_id != user_id:
            raise LookupError("Exam attempt not found.")
        if attempt.status != STATUS_IN_PROGRESS:
            raise RuntimeError("This exam attempt has already been submitted.")
        quiz = db.get(Quiz, attempt.quiz_id)
        if quiz is None:
            raise LookupError("Exam not found.")

        question = (
            db.query(Question)
            .filter(
                Question.id == question_id,
                Question.quiz_id == quiz.id,
                Question.is_active.is_(True),
                Question.deleted_at.is_(None),
            )
            .first()
        )
        if question is None:
            raise LookupError("Question not found in this exam.")

        _, is_correct = self.calculate_question_marks(question, answer_value)
        return {
            "question_id": question.id,
            "is_correct": is_correct,
            "correct_answer": question.correct_answer if quiz.show_correct_answers else None,
            "explanation": self.format_explanation(question) if quiz.show_explanations else None,
        }

    def build_attempt_review(
        self,
        attempt: QuizAttempt,
        quiz: Quiz,
        questions: list[Question],
        answers_by_question: dict[int, StudentAnswer],
    ) -> list[dict[str, Any]]:
        flagged_set = set(self.get_flagged_question_ids(attempt))
        review: list[dict[str, Any]] = []
        for question in questions:
            answer = answers_by_question.get(question.id)
            if answer is None:
                continue
            item: dict[str, Any] = {
                **self.sanitize_question(question),
                "answer": answer.answer_value,
                "is_correct": answer.is_correct,
                "is_flagged": question.id in flagged_set,
                "marks_obtained": answer.marks_obtained,
            }
            if quiz.show_correct_answers:
                item["correct_answer"] = question.correct_answer
            if quiz.show_explanations:
                item["explanation"] = self.format_explanation(question)
            review.append(item)
        return review


exam_service = ExamService()
