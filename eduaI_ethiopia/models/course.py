from datetime import datetime, timezone
from typing import Optional, Any
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Text, Float, JSON, ForeignKey, Index, UniqueConstraint,
)
from sqlalchemy.orm import relationship

from database.connection import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(500), nullable=False, index=True)
    slug = Column(String(500), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    short_description = Column(String(500), nullable=True)

    subject = Column(String(200), nullable=True, index=True)
    category = Column(String(200), nullable=True, index=True)
    subcategory = Column(String(200), nullable=True)

    grade_level = Column(String(100), nullable=True)
    language = Column(String(10), nullable=True, default="en")
    difficulty = Column(String(20), nullable=True, default="medium")

    cover_image_url = Column(String(1000), nullable=True)
    thumbnail_url = Column(String(1000), nullable=True)
    intro_video_url = Column(String(1000), nullable=True)

    teacher_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    is_published = Column(Boolean, nullable=False, default=False, index=True)
    published_at = Column(DateTime(timezone=True), nullable=True)
    is_featured = Column(Boolean, nullable=False, default=False, index=True)
    is_free = Column(Boolean, nullable=False, default=False)

    price = Column(Float, nullable=False, default=0.0)
    currency = Column(String(10), nullable=True, default="ETB")
    discount_percent = Column(Float, nullable=True)
    discount_start_at = Column(DateTime(timezone=True), nullable=True)
    discount_end_at = Column(DateTime(timezone=True), nullable=True)

    duration_hours = Column(Float, nullable=True)
    total_lessons = Column(Integer, nullable=False, default=0)
    total_quizzes = Column(Integer, nullable=False, default=0)
    total_assignments = Column(Integer, nullable=False, default=0)
    enrollment_count = Column(Integer, nullable=False, default=0, index=True)
    rating_count = Column(Integer, nullable=False, default=0)
    average_rating = Column(Float, nullable=True)

    curriculum_outline = Column(JSON, nullable=True, default=list)
    learning_objectives = Column(JSON, nullable=True, default=list)
    prerequisites = Column(JSON, nullable=True, default=list)
    tags = Column(JSON, nullable=True, default=list)
    additional_metadata = Column(JSON, nullable=True, default=dict)

    syllabus_pdf_url = Column(String(1000), nullable=True)
    certificate_template_id = Column(String(255), nullable=True)
    certificate_enabled = Column(Boolean, nullable=False, default=False)

    status = Column(String(50), nullable=False, default="draft", index=True)
    review_notes = Column(Text, nullable=True)
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    reviewed_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)
    deleted_at = Column(DateTime(timezone=True), nullable=True, index=True)

    teacher = relationship("User", foreign_keys=[teacher_id], lazy="joined")
    lessons = relationship("Lesson", back_populates="course", lazy="dynamic", cascade="all, delete-orphan")
    enrollments = relationship("Enrollment", back_populates="course", lazy="dynamic", cascade="all, delete-orphan")

    __table_args__ = (
        Index("ix_courses_subject_grade", "subject", "grade_level"),
    )

    @property
    def effective_price(self) -> float:
        p = float(self.price or 0.0)
        if self.discount_percent is not None:
            now = _utcnow()
            if (
                (self.discount_start_at is None or now >= self.discount_start_at)
                and (self.discount_end_at is None or now <= self.discount_end_at)
            ):
                dp = max(0.0, min(100.0, float(self.discount_percent or 0.0)))
                p = round(p * (1 - dp / 100.0), 2)
        return max(0.0, p)


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(500), nullable=False)
    slug = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    content_html = Column(Text, nullable=True)
    content_text = Column(Text, nullable=True)
    lesson_order = Column(Integer, nullable=False, default=0)
    section = Column(String(200), nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    video_url = Column(String(1000), nullable=True)
    audio_url = Column(String(1000), nullable=True)
    document_url = Column(String(1000), nullable=True)
    external_resource_url = Column(String(1000), nullable=True)
    is_published = Column(Boolean, nullable=False, default=False)
    is_free_preview = Column(Boolean, nullable=False, default=False)
    learning_objectives = Column(JSON, nullable=True, default=list)
    attachments = Column(JSON, nullable=True, default=list)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    course = relationship("Course", back_populates="lessons")
    progress_entries = relationship("LessonProgress", back_populates="lesson", lazy="dynamic", cascade="all, delete-orphan")


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String(50), nullable=False, default="not_started", index=True)
    progress_percent = Column(Float, nullable=False, default=0.0)
    completed_lessons_count = Column(Integer, nullable=False, default=0)
    total_lessons_count = Column(Integer, nullable=False, default=0)
    overall_score_percent = Column(Float, nullable=True)
    total_time_spent_minutes = Column(Integer, nullable=False, default=0)
    last_accessed_at = Column(DateTime(timezone=True), nullable=True)
    last_lesson_id = Column(Integer, ForeignKey("lessons.id", ondelete="SET NULL"), nullable=True)
    enrolled_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    dropped_at = Column(DateTime(timezone=True), nullable=True)
    payment_id = Column(Integer, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True)
    enrollment_method = Column(String(100), nullable=True)
    coupon_code = Column(String(100), nullable=True)
    final_grade = Column(String(20), nullable=True)
    certificate_issued = Column(Boolean, nullable=False, default=False)
    certificate_issued_at = Column(DateTime(timezone=True), nullable=True)
    certificate_url = Column(String(1000), nullable=True)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    __table_args__ = (
        UniqueConstraint("user_id", "course_id", name="uq_enrollments_user_course"),
    )

    course = relationship("Course", back_populates="enrollments")
    user = relationship("User", foreign_keys=[user_id])


class LessonProgress(Base):
    __tablename__ = "lesson_progress"

    id = Column(Integer, primary_key=True, autoincrement=True)
    enrollment_id = Column(Integer, ForeignKey("enrollments.id", ondelete="CASCADE"), nullable=False, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    is_completed = Column(Boolean, nullable=False, default=False, index=True)
    progress_percent = Column(Float, nullable=False, default=0.0)
    time_spent_seconds = Column(Integer, nullable=False, default=0)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    last_accessed_at = Column(DateTime(timezone=True), nullable=True)
    last_position_seconds = Column(Integer, nullable=True)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    __table_args__ = (
        UniqueConstraint("enrollment_id", "lesson_id", name="uq_lesson_progress_enrollment_lesson"),
    )
    lesson = relationship("Lesson", back_populates="progress_entries")


__all__ = ["Course", "Lesson", "Enrollment", "LessonProgress"]
