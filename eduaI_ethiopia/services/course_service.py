from __future__ import annotations
import re
from typing import Optional, Any
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from database.repositories import BaseRepository
from models.course import Course, Lesson, Enrollment, LessonProgress
from utils.helpers import generate_slug
from utils.validators import (
    validate_string_length, validate_currency, validate_positive_int,
    validate_grade_level, validate_url,
)
from utils.constants import (
    DIFFICULTY_EASY, DIFFICULTY_MEDIUM, DIFFICULTY_HARD,
    STATUS_PUBLISHED, STATUS_DRAFT, STATUS_REVIEW,
    STATUS_ACTIVE, STATUS_INACTIVE,
    STATUS_ENROLLED, STATUS_COMPLETED, STATUS_IN_PROGRESS,
    SUPPORTED_CURRENCIES,
)


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class CourseService:
    def __init__(self):
        self.course_repo = BaseRepository(Course)
        self.lesson_repo = BaseRepository(Lesson)
        self.enrollment_repo = BaseRepository(Enrollment)
        self.lesson_progress_repo = BaseRepository(LessonProgress)

    def _generate_unique_slug(
        self, db: Session, title: str, exclude_id: Optional[int] = None,
    ) -> str:
        base_slug = generate_slug(title)
        if not base_slug:
            base_slug = "untitled-course"
        if exclude_id is not None:
            slug = f"{base_slug}-1"
            counter = 2
        else:
            slug = base_slug
            counter = 2
        existing = self.course_repo.get_by_field(db, "slug", slug)
        while existing:
            if exclude_id is not None and existing.id == exclude_id:
                break
            slug = f"{base_slug}-{counter}"
            counter += 1
            existing = self.course_repo.get_by_field(db, "slug", slug)
        return slug

    def generate_unique_slug(
        self, db: Session, title: str, exclude_id: Optional[int] = None,
    ) -> str:
        return self._generate_unique_slug(db, title, exclude_id=exclude_id)

    def create_course(
        self,
        db: Session,
        title: str,
        teacher_id: int,
        created_by: int,
        description: Optional[str] = None,
        subject: Optional[str] = None,
        category: Optional[str] = None,
        subcategory: Optional[str] = None,
        grade_level: Optional[str] = None,
        language: Optional[str] = None,
        difficulty: str = DIFFICULTY_MEDIUM,
        cover_image_url: Optional[str] = None,
        thumbnail_url: Optional[str] = None,
        intro_video_url: Optional[str] = None,
        is_published: bool = False,
        is_featured: bool = False,
        is_free: bool = False,
        price: float = 0.0,
        currency: str = "ETB",
        discount_percent: float = 0.0,
        duration_hours: float = 0.0,
        total_lessons: int = 0,
        total_quizzes: int = 0,
        tags: Optional[list] = None,
        prerequisites: Optional[list] = None,
        learning_objectives: Optional[list] = None,
        curriculum: Optional[list] = None,
        syllabus_pdf_url: Optional[str] = None,
        certificate_enabled: bool = False,
        status: str = STATUS_DRAFT,
    ) -> Course:
        validate_string_length(title, "title", min_length=3, max_length=200)
        if description:
            validate_string_length(description, "description", max_length=10000)
        if grade_level:
            validate_grade_level(grade_level)
        if currency:
            validate_currency(currency)
        if price is not None:
            validate_positive_int(int(price * 100) if price else 0, "price", allow_zero=True)
        if duration_hours is not None:
            validate_positive_int(int(duration_hours) if duration_hours else 0, "duration_hours", allow_zero=True)
        if syllabus_pdf_url:
            validate_url(syllabus_pdf_url)
        slug = self._generate_unique_slug(db, title)
        course = Course(
            title=title,
            slug=slug,
            description=description,
            subject=subject,
            category=category,
            subcategory=subcategory,
            grade_level=grade_level,
            language=language,
            difficulty=difficulty,
            cover_image_url=cover_image_url,
            thumbnail_url=thumbnail_url,
            intro_video_url=intro_video_url,
            teacher_id=teacher_id,
            created_by=created_by,
            is_published=is_published,
            is_featured=is_featured,
            is_free=is_free,
            price=float(price or 0.0),
            currency=currency,
            discount_percent=float(discount_percent or 0.0),
            duration_hours=float(duration_hours or 0.0),
            total_lessons=int(total_lessons or 0),
            total_quizzes=int(total_quizzes or 0),
            enrollment_count=0,
            average_rating=0.0,
            rating_count=0,
            tags=tags or [],
            prerequisites=prerequisites or [],
            learning_objectives=learning_objectives or [],
            curriculum_outline=curriculum or [],
            syllabus_pdf_url=syllabus_pdf_url,
            certificate_enabled=certificate_enabled,
            status=status,
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(course)
        db.commit()
        db.refresh(course)
        return course

    def get_course(self, db: Session, course_id: int) -> Optional[Course]:
        return self.course_repo.get_by_id(db, course_id)

    def get_course_by_slug(self, db: Session, slug: str) -> Optional[Course]:
        return self.course_repo.get_by_field(db, "slug", slug)

    def get_all_courses(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 50,
        teacher_id: Optional[int] = None,
        subject: Optional[str] = None,
        category: Optional[str] = None,
        grade_level: Optional[str] = None,
        difficulty: Optional[str] = None,
        is_published: Optional[bool] = None,
        is_featured: Optional[bool] = None,
        is_free: Optional[bool] = None,
        search: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
    ) -> dict:
        filters: dict[str, Any] = {}
        if teacher_id is not None:
            filters["teacher_id"] = teacher_id
        if subject is not None:
            filters["subject"] = subject
        if category is not None:
            filters["category"] = category
        if grade_level is not None:
            filters["grade_level"] = grade_level
        if difficulty is not None:
            filters["difficulty"] = difficulty
        if is_published is not None:
            filters["is_published"] = is_published
        if is_featured is not None:
            filters["is_featured"] = is_featured
        if is_free is not None:
            filters["is_free"] = is_free
        if search:
            all_courses = self.course_repo.get_all(db)
            q = search.lower()
            results = [
                c for c in all_courses
                if (q in (getattr(c, "title", "") or "").lower()
                    or q in (getattr(c, "description", "") or "").lower()
                    or q in (getattr(c, "subject", "") or "").lower()
                    or q in (getattr(c, "category", "") or "").lower())
            ]
            total = len(results)
            start = (page - 1) * page_size
            end = start + page_size
            paged = results[start:end]
            total_pages = (total + page_size - 1) // page_size if page_size > 0 else 1
            return {
                "items": paged,
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1,
            }
        return self.course_repo.paginate(
            db, page, page_size, filters=filters,
            order_by="created_at", order="desc",
        )

    def update_course(
        self,
        db: Session,
        course_id: int,
        update_data: dict[str, Any],
    ) -> Optional[Course]:
        course = self.course_repo.get_by_id(db, course_id)
        if not course:
            return None
        safe_data: dict[str, Any] = {}
        safe_fields = {
            "title", "description", "subject", "category", "subcategory",
            "grade_level", "language", "difficulty",
            "cover_image_url", "thumbnail_url", "intro_video_url",
            "is_published", "is_featured", "is_free",
            "price", "currency", "discount_percent",
            "duration_hours", "total_lessons", "total_quizzes",
            "tags", "prerequisites", "learning_objectives", "curriculum",
            "syllabus_pdf_url", "certificate_enabled",
            "status", "review_notes", "reviewed_by", "reviewed_at",
        }
        for field, value in update_data.items():
            if field not in safe_fields:
                continue
            if field == "title":
                validate_string_length(value, "title", min_length=3, max_length=200)
                safe_data["slug"] = self._generate_unique_slug(db, value, exclude_id=course_id)
            safe_data[field] = value
        safe_data["updated_at"] = _utcnow()
        return self.course_repo.update(db, course, safe_data)

    def delete_course(self, db: Session, course_id: int, soft_delete: bool = True) -> bool:
        result = self.course_repo.delete(db, course_id, soft_delete=soft_delete)
        return result is not None

    def publish_course(self, db: Session, course_id: int) -> Optional[Course]:
        return self.update_course(db, course_id, {"is_published": True, "status": STATUS_PUBLISHED})

    def unpublish_course(self, db: Session, course_id: int) -> Optional[Course]:
        return self.update_course(db, course_id, {"is_published": False, "status": STATUS_DRAFT})

    def submit_for_review(self, db: Session, course_id: int) -> Optional[Course]:
        return self.update_course(db, course_id, {"status": STATUS_REVIEW})

    def enroll_student(
        self,
        db: Session,
        user_id: Optional[int] = None,
        course_id: Optional[int] = None,
        payment_id: Optional[int] = None,
        enrollment_method: str = "manual",
        coupon_code: Optional[str] = None,
        student_id: Optional[int] = None,
        **kwargs: Any,
    ) -> Enrollment:
        uid = user_id if user_id is not None else student_id
        cid = course_id or kwargs.get("course_id")
        existing = db.query(Enrollment).filter(
            Enrollment.user_id == uid, Enrollment.course_id == cid,
        ).first()
        if existing:
            return existing
        course = self.course_repo.get_by_id(db, cid)
        total_lessons = getattr(course, "total_lessons", 0) if course else 0
        enrollment = Enrollment(
            user_id=uid,
            course_id=cid,
            status=STATUS_ENROLLED,
            progress_percent=0.0,
            completed_lessons_count=0,
            total_lessons_count=total_lessons,
            overall_score_percent=0.0,
            total_time_spent_minutes=0,
            last_accessed_at=_utcnow(),
            enrolled_at=_utcnow(),
            payment_id=payment_id,
            enrollment_method=enrollment_method,
            coupon_code=coupon_code,
        )
        db.add(enrollment)
        if course:
            course.enrollment_count = (course.enrollment_count or 0) + 1
            course.updated_at = _utcnow()
            db.add(course)
        db.commit()
        db.refresh(enrollment)
        return enrollment

    def get_enrollment(self, db: Session, enrollment_id: int) -> Optional[Enrollment]:
        return self.enrollment_repo.get_by_id(db, enrollment_id)

    def get_user_enrollments(
        self, db: Session, user_id: int, status: Optional[str] = None,
    ) -> list:
        filters: dict[str, Any] = {"user_id": user_id}
        if status:
            filters["status"] = status
        return self.enrollment_repo.get_all_by_field(db, "user_id", user_id)

    def get_course_enrollments(
        self, db: Session, course_id: int, page: int = 1, page_size: int = 50,
    ) -> dict:
        return self.enrollment_repo.paginate(
            db, page, page_size, filters={"course_id": course_id},
            order_by="enrolled_at", order="desc",
        )

    def update_progress(
        self,
        db: Session,
        enrollment_id: Optional[int] = None,
        lesson_id: Optional[int] = None,
        progress_percent: float = 0.0,
        time_spent_seconds: int = 0,
        is_completed: bool = False,
        user_id: Optional[int] = None,
        student_id: Optional[int] = None,
        course_id: Optional[int] = None,
        completed: Optional[bool] = None,
        minutes_spent: Optional[int] = None,
        notes: Optional[str] = None,
        **kwargs: Any,
    ) -> Optional[LessonProgress]:
        uid = user_id if user_id is not None else student_id
        if completed is not None:
            is_completed = completed
        if minutes_spent is not None:
            time_spent_seconds = int(minutes_spent) * 60

        enrollment = None
        if enrollment_id is not None:
            enrollment = self.enrollment_repo.get_by_id(db, enrollment_id)
        elif uid is not None and course_id is not None:
            enrollment = db.query(Enrollment).filter(
                Enrollment.user_id == uid,
                Enrollment.course_id == course_id,
            ).first()

        if not enrollment:
            return None
        actual_enrollment_id = enrollment.id
        existing = db.query(LessonProgress).filter(
            LessonProgress.enrollment_id == actual_enrollment_id,
            LessonProgress.lesson_id == lesson_id,
        ).first()
        now = _utcnow()
        if existing:
            updates: dict[str, Any] = {
                "progress_percent": 100.0 if is_completed else max(0.0, min(100.0, float(progress_percent))),
                "time_spent_seconds": (existing.time_spent_seconds or 0) + int(time_spent_seconds or 0),
                "last_accessed_at": now,
            }
            if is_completed != bool(existing.is_completed):
                updates["is_completed"] = is_completed
                updates["completed_at"] = now if is_completed else None
            self.lesson_progress_repo.update(db, existing, updates)
            progress = existing
        else:
            progress = LessonProgress(
                enrollment_id=actual_enrollment_id,
                lesson_id=lesson_id,
                user_id=uid,
                is_completed=is_completed,
                progress_percent=100.0 if is_completed else max(0.0, min(100.0, float(progress_percent))),
                time_spent_seconds=int(time_spent_seconds or 0),
                started_at=now,
                completed_at=now if is_completed else None,
                last_accessed_at=now,
            )
            db.add(progress)
            db.flush()

        # Recompute exact enrollment completion metrics from published lessons
        published_lessons = self.get_course_lessons(db, enrollment.course_id, only_published=True)
        published_ids = [int(l.id) for l in published_lessons]
        total = len(published_ids) or enrollment.total_lessons_count or 1
        enrollment.total_lessons_count = total

        completed_query = db.query(LessonProgress).filter(
            LessonProgress.enrollment_id == actual_enrollment_id,
            LessonProgress.is_completed.is_(True),
        )
        if published_ids:
            completed_query = completed_query.filter(LessonProgress.lesson_id.in_(published_ids))
        completed_count = completed_query.count()
        enrollment.completed_lessons_count = completed_count
        enrollment.progress_percent = min(100.0, round((completed_count / total) * 100.0, 2))
        enrollment.last_accessed_at = now
        enrollment.total_time_spent_minutes = (enrollment.total_time_spent_minutes or 0) + (int(time_spent_seconds or 0) // 60)
        if enrollment.progress_percent >= 100.0:
            enrollment.status = STATUS_COMPLETED
            enrollment.completed_at = now
        elif completed_count > 0:
            enrollment.status = STATUS_IN_PROGRESS
            enrollment.completed_at = None
        db.add(enrollment)
        db.commit()
        db.refresh(progress)
        return progress

    def add_lesson(
        self,
        db: Session,
        course_id: int,
        title: str,
        description: Optional[str] = None,
        content: Optional[str] = None,
        lesson_order: int = 1,
        section: Optional[str] = None,
        video_url: Optional[str] = None,
        audio_url: Optional[str] = None,
        document_url: Optional[str] = None,
        external_url: Optional[str] = None,
        is_published: bool = False,
        is_free_preview: bool = False,
        learning_objectives: Optional[list] = None,
        attachments: Optional[list] = None,
    ) -> Lesson:
        course = self.course_repo.get_by_id(db, course_id)
        if not course:
            raise ValueError(f"Course {course_id} not found")
        validate_string_length(title, "title", min_length=2, max_length=300)
        slug = generate_slug(f"{title}-{course_id}")
        lesson = Lesson(
            course_id=course_id,
            title=title,
            slug=slug,
            description=description,
            content=content,
            lesson_order=lesson_order,
            section=section,
            video_url=video_url,
            audio_url=audio_url,
            document_url=document_url,
            external_url=external_url,
            is_published=is_published,
            is_free_preview=is_free_preview,
            learning_objectives=learning_objectives or [],
            attachments=attachments or [],
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(lesson)
        course.total_lessons = (course.total_lessons or 0) + 1
        course.updated_at = _utcnow()
        db.add(course)
        db.commit()
        db.refresh(lesson)
        return lesson

    def get_lesson(self, db: Session, lesson_id: int) -> Optional[Lesson]:
        return self.lesson_repo.get_by_id(db, lesson_id)

    def get_course_lessons(self, db: Session, course_id: int, only_published: bool = True) -> list:
        lessons = self.lesson_repo.get_all_by_field(db, "course_id", course_id)
        if only_published:
            lessons = [l for l in lessons if getattr(l, "is_published", False)]
        lessons.sort(key=lambda x: getattr(x, "lesson_order", 0))
        return lessons

    def exists(self, db: Session, course_id: int) -> bool:
        return self.course_repo.exists(db, course_id)

    def get_featured_courses(self, db: Session, limit: int = 10) -> list:
        all_courses = self.course_repo.get_all(db)
        featured = [c for c in all_courses if getattr(c, "is_featured", False) and getattr(c, "is_published", False)]
        return featured[:limit]


course_service = CourseService()
