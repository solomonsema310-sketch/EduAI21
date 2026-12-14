from __future__ import annotations
import inspect
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Body, Query, status
from sqlalchemy.orm import Session

from database.connection import get_db
from api.middlewares.auth_middleware import (
    get_current_user,
    get_current_actor,
    get_optional_actor,
    get_optional_current_user,
    RequireRole,
)
from curriculum_notes_data import get_structured_notes_for_lesson
from models.course import Enrollment, LessonProgress
from services.course_service import course_service
from services.content_service import content_service
from actors.base_actor import BaseActor
from utils.constants import (
    ROLE_TEACHER, ROLE_STUDENT, ROLE_CONTENT_CREATOR,
    ALL_ADMIN_ROLES,
)

router = APIRouter(prefix="/courses", tags=["Courses"])


TEACHER_ROLES = {ROLE_TEACHER, ROLE_CONTENT_CREATOR, *ALL_ADMIN_ROLES}


def _to_dict(obj, extra_fields: Optional[set] = None) -> dict[str, Any]:
    if obj is None:
        return {}
    if hasattr(obj, "to_dict"):
        try:
            d = obj.to_dict()
            if isinstance(d, dict):
                return d
        except Exception:
            pass
    exclude = {"_sa_instance_state"}
    fields = extra_fields or set()
    data: dict[str, Any] = {}
    for key in set(list(vars(obj).keys()) + list(fields)):
        if key in exclude:
            continue
        try:
            v = getattr(obj, key, None)
        except Exception:
            continue
        if hasattr(v, "isoformat"):
            try:
                v = v.isoformat()
            except Exception:
                v = str(v)
        data[key] = v
    return data


@router.get("")
async def list_courses(
    teacher_id: Optional[int] = Query(None),
    subject: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    grade_level: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None),
    is_published: Optional[bool] = Query(True),
    is_featured: Optional[bool] = Query(None),
    is_free: Optional[bool] = Query(None),
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    actor: BaseActor = Depends(get_optional_actor),
    db: Session = Depends(get_db),
):
    allow_drafts = actor.role in TEACHER_ROLES or actor.role in ALL_ADMIN_ROLES
    filters: dict[str, Any] = {}
    if teacher_id is not None:
        filters["teacher_id"] = teacher_id
    if subject:
        filters["subject"] = subject
    if category:
        filters["category"] = category
    if grade_level:
        filters["grade_level"] = grade_level
    if difficulty:
        filters["difficulty"] = difficulty
    if is_featured is not None:
        filters["is_featured"] = is_featured
    if is_free is not None:
        filters["is_free"] = is_free
    if is_published is not None and (is_published or not allow_drafts):
        filters["is_published"] = is_published
    result = course_service.get_all_courses(
        db,
        page=page,
        page_size=page_size,
        search=search,
        **filters,
    )
    items = result.get("items", []) if isinstance(result, dict) else (result or [])
    total = result.get("total", len(items)) if isinstance(result, dict) else len(items)
    return {
        "success": True,
        "data": {
            "items": [_to_dict(c) for c in items],
            "total": total,
            "page": page,
            "page_size": page_size,
        },
    }


@router.get("/featured")
async def list_featured_courses(
    limit: int = Query(12, ge=1, le=100),
    db: Session = Depends(get_db),
):
    courses = course_service.get_featured_courses(db, limit=limit) or []
    return {
        "success": True,
        "data": {"items": [_to_dict(c) for c in courses], "count": len(courses)},
    }


@router.get("/{course_id}")
async def get_course(
    course_id: int,
    db: Session = Depends(get_db),
):
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    return {
        "success": True,
        "data": _to_dict(course),
    }


@router.get("/slug/{slug}")
async def get_course_by_slug(
    slug: str,
    db: Session = Depends(get_db),
):
    course = course_service.get_course_by_slug(db, slug=slug)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    return {
        "success": True,
        "data": _to_dict(course),
    }


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_course(
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    if role not in TEACHER_ROLES:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only teachers, content creators, and admins can create courses.",
        )
    creator_id = int(getattr(current_user, "id", 0) or 0)
    data = dict(payload)
    if not data.get("teacher_id"):
        data["teacher_id"] = creator_id
    data.setdefault("created_by", creator_id)
    allowed = {
        name
        for name in inspect.signature(
            course_service.create_course
        ).parameters
        if name not in {"self", "db"}
    }
    missing = {"title"} - set(data)
    if missing:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Missing required fields: {', '.join(sorted(missing))}.",
        )
    course = course_service.create_course(
        db, **{key: value for key, value in data.items() if key in allowed}
    )
    return {
        "success": True,
        "message": "Course created successfully.",
        "data": _to_dict(course),
    }


@router.put("/{course_id}")
async def update_course(
    course_id: int,
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_owner = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to edit this course.",
        )
    updated = course_service.update_course(
        db, course_id=course_id, **payload
    )
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to update course.",
        )
    return {
        "success": True,
        "message": "Course updated successfully.",
        "data": _to_dict(updated),
    }


@router.delete("/{course_id}")
async def delete_course(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_owner = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to delete this course.",
        )
    deleted = course_service.delete_course(db, course_id=course_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to delete course.",
        )
    return {
        "success": True,
        "message": "Course deleted successfully.",
    }


@router.post("/{course_id}/publish")
async def publish_course(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_owner = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    publish_approvers = {"content_admin", "system_admin", "education_admin"}
    if role not in publish_approvers and not is_owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to publish this course.",
        )
    updated = course_service.publish_course(db, course_id=course_id)
    return {
        "success": bool(updated),
        "message": "Course published." if updated else "Failed to publish.",
        "data": _to_dict(updated) if updated else None,
    }


@router.post("/{course_id}/unpublish")
async def unpublish_course(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_owner = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to unpublish this course.",
        )
    updated = course_service.unpublish_course(db, course_id=course_id)
    return {
        "success": bool(updated),
        "message": "Course unpublished." if updated else "Failed.",
        "data": _to_dict(updated) if updated else None,
    }


@router.post("/{course_id}/submit-review")
async def submit_course_for_review(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_owner = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to submit this course.",
        )
    updated = course_service.submit_for_review(db, course_id=course_id)
    return {
        "success": bool(updated),
        "message": "Course submitted for review." if updated else "Failed.",
        "data": _to_dict(updated) if updated else None,
    }


@router.post("/{course_id}/enroll")
async def enroll_in_course(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    enrollment = course_service.enroll_student(
        db, course_id=course_id, user_id=uid, student_id=uid
    )
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to enroll in course.",
        )
    return {
        "success": True,
        "message": "Successfully enrolled in course.",
        "data": _to_dict(enrollment),
    }


@router.get("/{course_id}/enrollments")
async def list_course_enrollments(
    course_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_teacher = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_teacher:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only course teacher or admins can view enrollments.",
        )
    enrollments = course_service.get_course_enrollments(
        db, course_id=course_id, page=page, page_size=page_size
    ) or []
    total = len(enrollments) if not isinstance(enrollments, dict) else enrollments.get("total", 0)
    items = enrollments if not isinstance(enrollments, dict) else enrollments.get("items", [])
    return {
        "success": True,
        "data": {
            "items": [_to_dict(e) for e in items],
            "total": total,
            "page": page,
            "page_size": page_size,
        },
    }


@router.post("/{course_id}/lessons")
async def add_lesson(
    course_id: int,
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    uid = int(getattr(current_user, "id", 0) or 0)
    course = course_service.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found.",
        )
    is_teacher = (
        int(getattr(course, "teacher_id", 0) or 0) == uid
        or int(getattr(course, "created_by", 0) or 0) == uid
    )
    if role not in ALL_ADMIN_ROLES and not is_teacher:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to add lessons to this course.",
        )
    data = dict(payload)
    data["course_id"] = course_id
    lesson = course_service.add_lesson(db, **data)
    return {
        "success": True,
        "message": "Lesson added successfully.",
        "data": _to_dict(lesson),
    }


@router.get("/{course_id}/lessons")
async def list_course_lessons(
    course_id: int,
    current_user=Depends(get_optional_current_user),
    db: Session = Depends(get_db),
):
    course = course_service.get_course(db, course_id=course_id)
    subject = getattr(course, "subject", None) or "Curriculum"
    grade = getattr(course, "grade_level", None) or "Grade 10"
    lessons = course_service.get_course_lessons(db, course_id=course_id) or []

    completed_ids: set[int] = set()
    if current_user is not None and lessons:
        uid = int(getattr(current_user, "id", 0) or 0)
        lesson_ids = [int(l.id) for l in lessons]
        rows = (
            db.query(LessonProgress.lesson_id)
            .filter(
                LessonProgress.user_id == uid,
                LessonProgress.lesson_id.in_(lesson_ids),
                LessonProgress.is_completed.is_(True),
            )
            .all()
        )
        completed_ids = {int(r[0]) for r in rows}

    serialized_items = []
    for l in lessons:
        item = _to_dict(l)
        meta = item.get("additional_metadata")
        structured = meta.get("structured_notes") if isinstance(meta, dict) else None
        if not isinstance(structured, dict) or not structured.get("overview"):
            structured = get_structured_notes_for_lesson(
                title=item.get("title") or "",
                subject=subject,
                grade_level=grade,
                raw_text=item.get("content_text") or "",
            )
        item["structured_notes"] = structured
        item["is_completed"] = int(l.id) in completed_ids
        serialized_items.append(item)

    return {
        "success": True,
        "data": {
            "items": serialized_items,
            "total": len(serialized_items),
            "completed_lesson_ids": sorted(completed_ids),
        },
    }


@router.get("/{course_id}/progress")
async def get_course_progress(
    course_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    enrollment = (
        db.query(Enrollment)
        .filter(Enrollment.user_id == uid, Enrollment.course_id == course_id)
        .first()
    )
    lessons = course_service.get_course_lessons(db, course_id=course_id) or []
    lesson_ids = [int(l.id) for l in lessons]
    completed_ids: list[int] = []
    if lesson_ids:
        rows = (
            db.query(LessonProgress.lesson_id)
            .filter(
                LessonProgress.user_id == uid,
                LessonProgress.lesson_id.in_(lesson_ids),
                LessonProgress.is_completed.is_(True),
            )
            .all()
        )
        completed_ids = sorted(int(r[0]) for r in rows)

    total_lessons = len(lessons) or (enrollment.total_lessons_count if enrollment else 0)
    progress_percent = (
        min(100.0, round((len(completed_ids) / total_lessons) * 100.0, 2))
        if total_lessons > 0
        else 0.0
    )
    return {
        "success": True,
        "data": {
            "course_id": course_id,
            "enrolled": enrollment is not None,
            "status": enrollment.status if enrollment else "not_enrolled",
            "progress_percent": progress_percent,
            "completed_lessons_count": len(completed_ids),
            "total_lessons_count": total_lessons,
            "completed_lesson_ids": completed_ids,
        },
    }


@router.post("/{course_id}/progress")
async def update_course_progress(
    course_id: int,
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    lesson_id = payload.get("lesson_id")
    if lesson_id is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="lesson_id is required.",
        )
    completed = bool(payload.get("completed", True))
    progress = course_service.update_progress(
        db,
        student_id=uid,
        course_id=course_id,
        lesson_id=lesson_id,
        completed=completed,
        minutes_spent=payload.get("minutes_spent"),
        notes=payload.get("notes"),
    )
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to update progress. Are you enrolled?",
        )
    return {
        "success": True,
        "message": "Progress updated.",
        "data": _to_dict(progress),
    }


@router.post("/{course_id}/lessons/{lesson_id}/generate-questions")
async def generate_questions_for_lesson_route(
    course_id: int,
    lesson_id: int,
    payload: Optional[dict] = Body(default=None),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = getattr(current_user, "role", "")
    if role not in TEACHER_ROLES:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only teachers and admins can generate questions.",
        )
    lesson = course_service.get_lesson(db, lesson_id=lesson_id)
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lesson not found.",
        )
    topic = getattr(lesson, "title", "") or getattr(lesson, "topic", "") or f"Lesson {lesson_id}"
    num = 5
    q_type = "multiple_choice"
    if payload:
        num = int(payload.get("num_questions") or payload.get("total_questions") or 5)
        q_type = payload.get("question_type") or payload.get("q_type") or q_type
    questions = content_service.generate_questions_for_lesson(
        topic=topic,
        lesson_id=lesson_id,
        num_questions=num,
        question_type=q_type,
        difficulty=getattr(lesson, "difficulty", None),
    )
    return {
        "success": True,
        "data": {
            "lesson_id": lesson_id,
            "course_id": course_id,
            "questions": questions,
        },
    }


@router.get("/{course_id}/lessons/{lesson_id}/ai-explain")
async def ai_explain_lesson_route(
    course_id: int,
    lesson_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    lesson = course_service.get_lesson(db, lesson_id=lesson_id)
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lesson not found.",
        )
    course = course_service.get_course(db, course_id=course_id)
    subject = getattr(course, "subject", None)
    grade = getattr(course, "grade_level", None)
    from ai.gemini_client import gemini_client
    explanation = gemini_client.explain_concept(
        concept=lesson.title,
        subject=subject,
        grade_level=grade,
    )
    return {
        "success": True,
        "data": {
            "course_id": course_id,
            "lesson_id": lesson_id,
            "title": lesson.title,
            "explanation": explanation["explanation"],
            "model": explanation.get("model", "gemini-1.5-flash"),
        },
    }
