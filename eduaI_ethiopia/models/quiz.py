from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Text, Float, JSON, ForeignKey, Index, UniqueConstraint,
)
from sqlalchemy.orm import relationship

from database.connection import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id", ondelete="SET NULL"), nullable=True, index=True)
    teacher_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title = Column(String(500), nullable=False)
    slug = Column(String(500), nullable=False, index=True)
    description = Column(Text, nullable=True)
    instructions = Column(Text, nullable=True)
    quiz_type = Column(String(50), nullable=False, default="standard")
    difficulty = Column(String(20), nullable=True, default="medium")
    subject = Column(String(200), nullable=True)
    grade_level = Column(String(100), nullable=True)
    topics = Column(JSON, nullable=True, default=list)
    tags = Column(JSON, nullable=True, default=list)
    time_limit_minutes = Column(Integer, nullable=True)
    passing_score_percent = Column(Float, nullable=False, default=50.0)
    max_attempts = Column(Integer, nullable=False, default=3)
    shuffle_questions = Column(Boolean, nullable=False, default=False)
    shuffle_options = Column(Boolean, nullable=False, default=False)
    show_correct_answers = Column(Boolean, nullable=False, default=True)
    show_explanations = Column(Boolean, nullable=False, default=True)
    allow_backtracking = Column(Boolean, nullable=False, default=True)
    is_published = Column(Boolean, nullable=False, default=False, index=True)
    published_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)
    deleted_at = Column(DateTime(timezone=True), nullable=True, index=True)
    additional_metadata = Column(JSON, nullable=True, default=dict)

    questions = relationship("Question", back_populates="quiz", lazy="dynamic", cascade="all, delete-orphan")
    attempts = relationship("QuizAttempt", back_populates="quiz", lazy="dynamic", cascade="all, delete-orphan")


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id", ondelete="CASCADE"), nullable=True, index=True)
    question_bank_id = Column(Integer, nullable=True, index=True)
    question_type = Column(String(50), nullable=False, default="multiple_choice", index=True)
    difficulty = Column(String(20), nullable=True, default="medium")
    subject = Column(String(200), nullable=True)
    topic = Column(String(200), nullable=True)
    grade_level = Column(String(100), nullable=True)
    bloom_taxonomy_level = Column(String(50), nullable=True)
    question_text = Column(Text, nullable=False)
    question_html = Column(Text, nullable=True)
    image_url = Column(String(1000), nullable=True)
    audio_url = Column(String(1000), nullable=True)
    options = Column(JSON, nullable=True, default=list)
    correct_answer = Column(JSON, nullable=True)
    acceptable_answers = Column(JSON, nullable=True, default=list)
    explanation = Column(Text, nullable=True)
    hints = Column(JSON, nullable=True, default=list)
    marks = Column(Float, nullable=False, default=1.0)
    negative_marks = Column(Float, nullable=False, default=0.0)
    is_partial_credit_allowed = Column(Boolean, nullable=False, default=False)
    display_order = Column(Integer, nullable=False, default=0)
    estimated_time_seconds = Column(Integer, nullable=True)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, index=True)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)
    deleted_at = Column(DateTime(timezone=True), nullable=True, index=True)

    quiz = relationship("Quiz", back_populates="questions")
    student_answers = relationship("StudentAnswer", back_populates="question", lazy="dynamic", cascade="all, delete-orphan")


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    enrollment_id = Column(Integer, ForeignKey("enrollments.id", ondelete="SET NULL"), nullable=True, index=True)
    attempt_number = Column(Integer, nullable=False, default=1)
    status = Column(String(50), nullable=False, default="pending", index=True)
    started_at = Column(DateTime(timezone=True), nullable=True)
    submitted_at = Column(DateTime(timezone=True), nullable=True)
    graded_at = Column(DateTime(timezone=True), nullable=True)
    graded_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    time_spent_seconds = Column(Integer, nullable=True)
    total_marks = Column(Float, nullable=True)
    marks_obtained = Column(Float, nullable=True)
    score_percent = Column(Float, nullable=True)
    is_passed = Column(Boolean, nullable=True)
    correct_count = Column(Integer, nullable=True)
    incorrect_count = Column(Integer, nullable=True)
    unanswered_count = Column(Integer, nullable=True)
    partially_correct_count = Column(Integer, nullable=True)
    overall_feedback = Column(Text, nullable=True)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    __table_args__ = (
        Index("ix_quiz_attempts_user_quiz", "user_id", "quiz_id"),
    )
    quiz = relationship("Quiz", back_populates="attempts")
    answers = relationship("StudentAnswer", back_populates="attempt", lazy="dynamic", cascade="all, delete-orphan")


class StudentAnswer(Base):
    __tablename__ = "student_answers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    attempt_id = Column(Integer, ForeignKey("quiz_attempts.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    answer_value = Column(JSON, nullable=True)
    answer_text = Column(Text, nullable=True)
    selected_option_ids = Column(JSON, nullable=True, default=list)
    is_answered = Column(Boolean, nullable=False, default=False)
    is_correct = Column(Boolean, nullable=True, index=True)
    is_partially_correct = Column(Boolean, nullable=False, default=False)
    marks_allocated = Column(Float, nullable=True)
    marks_obtained = Column(Float, nullable=True)
    teacher_feedback = Column(Text, nullable=True)
    auto_feedback = Column(Text, nullable=True)
    time_spent_seconds = Column(Integer, nullable=True)
    graded_at = Column(DateTime(timezone=True), nullable=True)
    graded_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    attempt = relationship("QuizAttempt", back_populates="answers")
    question = relationship("Question", back_populates="student_answers")


__all__ = ["Quiz", "Question", "QuizAttempt", "StudentAnswer"]
