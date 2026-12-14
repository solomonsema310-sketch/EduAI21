from __future__ import annotations
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Body, Query, status
from sqlalchemy.orm import Session

from database.connection import get_db
from api.middlewares.auth_middleware import (
    get_current_user,
    get_current_actor,
    RequireRole,
)
from services.user_service import user_service
from services.analytics_service import analytics_service
from services.course_service import course_service
from services.notification_service import notification_service
from actors.base_actor import BaseActor

router = APIRouter(prefix="/users", tags=["Users"])


def _user_to_dict(user) -> dict[str, Any]:
    if user is None:
        return {}
    if hasattr(user, "to_dict"):
        try:
            return user.to_dict()
        except Exception:
            pass
    return {
        "id": int(getattr(user, "id", 0) or 0),
        "email": getattr(user, "email", None),
        "username": getattr(user, "username", None),
        "first_name": getattr(user, "first_name", None),
        "last_name": getattr(user, "last_name", None),
        "full_name": " ".join(
            filter(None, [
                str(getattr(user, "first_name", "") or ""),
                str(getattr(user, "last_name", "") or ""),
            ])
        ) or None,
        "role": getattr(user, "role", None),
        "phone": getattr(user, "phone", None),
        "region": getattr(user, "region", None),
        "school": getattr(user, "school", None),
        "grade_level": getattr(user, "grade_level", None),
        "language": getattr(user, "language", None),
        "is_active": bool(getattr(user, "is_active", True)),
        "is_verified": bool(getattr(user, "is_verified", False)),
        "is_suspended": bool(getattr(user, "is_suspended", False)),
        "avatar_url": getattr(user, "avatar_url", None),
        "bio": getattr(user, "bio", None),
        "created_at": (
            getattr(user, "created_at").isoformat()
            if getattr(user, "created_at", None) else None
        ),
        "updated_at": (
            getattr(user, "updated_at").isoformat()
            if getattr(user, "updated_at", None) else None
        ),
    }


@router.get("/me")
async def get_me(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user_dict = _user_to_dict(current_user)
    uid = int(getattr(current_user, "id", 0) or 0)
    try:
        enrollments = course_service.get_user_enrollments(db, user_id=uid)
        user_dict["enrollments_count"] = len(enrollments or [])
    except Exception:
        pass
    return {
        "success": True,
        "data": user_dict,
    }


@router.put("/me")
async def update_me(
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    safe_fields = {
        "first_name", "last_name", "phone", "region", "school",
        "grade_level", "language", "avatar_url", "bio", "date_of_birth",
        "address", "gender",
    }
    update_data = {k: v for k, v in payload.items() if k in safe_fields}
    uid = int(getattr(current_user, "id", 0) or 0)
    updated = user_service.update_user(db, user_id=uid, **update_data)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )
    return {
        "success": True,
        "message": "Profile updated successfully.",
        "data": _user_to_dict(updated),
    }


@router.get("/me/dashboard")
async def my_dashboard(
    actor: BaseActor = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    data = actor.get_dashboard_data(db)
    return {
        "success": True,
        "data": data,
    }


@router.get("/me/progress")
async def my_progress(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    try:
        data = analytics_service.get_student_progress(db, student_id=uid)
    except Exception as e:
        data = {"error": str(e), "overall_progress": 0.0, "overall_percent": 0.0}
    return {
        "success": True,
        "data": data,
    }


@router.get("/me/enrollments")
async def my_enrollments(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    enrollments = course_service.get_user_enrollments(db, user_id=uid) or []
    start = (page - 1) * page_size
    return {
        "success": True,
        "data": {
            "items": enrollments[start : start + page_size],
            "total": len(enrollments),
            "page": page,
            "page_size": page_size,
        },
    }


@router.get("/me/notifications")
async def my_notifications(
    category: Optional[str] = Query(None),
    only_unread: bool = Query(False),
    include_archived: bool = Query(False),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    result = notification_service.get_user_notifications(
        db,
        user_id=uid,
        category=category,
        only_unread=only_unread,
        include_archived=include_archived,
        page=page,
        page_size=page_size,
    ) or {}
    return {
        "success": True,
        "data": result,
    }


@router.post("/me/notifications/{notification_id}/read")
async def mark_notification_read(
    notification_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    result = notification_service.mark_as_read(
        db, notification_id=notification_id, user_id=uid
    )
    return {
        "success": bool(result),
        "message": "Notification marked as read.",
    }


@router.post("/me/notifications/read-all")
async def mark_all_notifications_read(
    category: Optional[str] = Query(None),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = int(getattr(current_user, "id", 0) or 0)
    result = notification_service.mark_all_as_read(
        db, user_id=uid, category=category
    )
    return {
        "success": True,
        "data": {"count": int(result or 0)},
        "message": "All notifications marked as read.",
    }


@router.get("/{user_id}")
async def get_user_by_id(
    user_id: int,
    actor: BaseActor = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    uid = int(getattr(actor._user, "id", 0) or getattr(actor, "_user_id", 0) or 0)
    if user_id != uid:
        admin_roles = {
            "system_admin", "content_admin", "education_admin",
            "finance_admin", "marketing_admin", "support_admin",
            "school_admin",
        }
        if actor.role not in admin_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to view this user.",
            )
    user = user_service.user_repo.get_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )
    return {
        "success": True,
        "data": _user_to_dict(user),
    }


@router.get("")
async def list_users(
    search: Optional[str] = Query(None),
    role: Optional[str] = Query(None),
    is_active: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    actor: BaseActor = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    admin_roles = {
        "system_admin", "content_admin", "education_admin",
        "finance_admin", "marketing_admin", "support_admin",
        "school_admin",
    }
    if actor.role not in admin_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to list users.",
        )
    try:
        result = user_service.user_repo.get_all(db)
    except Exception:
        result = []
    users = list(result or [])
    if role:
        users = [u for u in users if getattr(u, "role", "") == role]
    if is_active is not None:
        users = [u for u in users if bool(getattr(u, "is_active", True)) == is_active]
    if search:
        q = search.lower()
        users = [
            u for u in users
            if q in (getattr(u, "email", "") or "").lower()
            or q in (getattr(u, "username", "") or "").lower()
            or q in (getattr(u, "first_name", "") or "").lower()
            or q in (getattr(u, "last_name", "") or "").lower()
        ]
    total = len(users)
    start = (page - 1) * page_size
    end = start + page_size
    paged = users[start:end]
    return {
        "success": True,
        "data": {
            "items": [_user_to_dict(u) for u in paged],
            "total": total,
            "page": page,
            "page_size": page_size,
        },
    }
