from __future__ import annotations
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Request, status, Body
from sqlalchemy.orm import Session

from database.connection import get_db
from api.middlewares.auth_middleware import (
    get_current_user,
    get_client_ip,
)
from services.auth_service import auth_service, AuthService
from services.user_service import user_service
from utils.constants import ROLE_STUDENT, ROLE_TEACHER, ROLE_PARENT

router = APIRouter(prefix="/auth", tags=["Authentication"])


def _user_to_dict(user) -> dict[str, Any]:
    if isinstance(user, dict):
        return user
    try:
        d = user.to_dict() if hasattr(user, "to_dict") else {}
        if d:
            return d
    except Exception:
        pass
    return {
        "id": int(getattr(user, "id", 0) or 0),
        "email": getattr(user, "email", None),
        "username": getattr(user, "username", None),
        "first_name": getattr(user, "first_name", None),
        "last_name": getattr(user, "last_name", None),
        "role": getattr(user, "role", ROLE_STUDENT),
        "is_active": bool(getattr(user, "is_active", True)),
        "is_verified": bool(getattr(user, "is_verified", False)),
        "is_suspended": bool(getattr(user, "is_suspended", False)),
        "created_at": (
            getattr(user, "created_at").isoformat()
            if getattr(user, "created_at", None) else None
        ),
    }


def _validate_email_format(email: str) -> None:
    from utils.validators import validate_email
    result = validate_email(email)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=f"Invalid email address: '{email}'",
        )


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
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
    role = (payload.get("role") or ROLE_STUDENT).strip().lower() or ROLE_STUDENT
    allowed_roles = {ROLE_STUDENT, ROLE_TEACHER, ROLE_PARENT}
    if role not in allowed_roles:
        role = ROLE_STUDENT
    accepted_fields = {
        "full_name", "username", "first_name", "last_name",
        "phone", "grade_level", "school",
    }
    data = {
        key: value
        for key, value in payload.items()
        if key in accepted_fields
    }
    data.update({"email": email, "password": password, "role": role})
    new_user = auth_service.register_user(db, **data)
    return {
        "success": True,
        "message": "User registered successfully. Please verify your email.",
        "data": _user_to_dict(new_user),
    }


@router.post("/login")
async def login(
    request: Request,
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    email_or_username = (payload.get("email") or payload.get("username") or "").strip()
    password = payload.get("password")
    if not email_or_username:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email or username is required.",
        )
    if not password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Password is required.",
        )
    ip_address = get_client_ip(request)
    result = auth_service.login(
        db,
        email=email_or_username,
        password=password,
        ip_address=ip_address,
    )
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


@router.get("/google/config")
async def google_config():
    from config.settings import settings

    client_id = (getattr(settings, "GOOGLE_CLIENT_ID", None) or "").strip()
    return {
        "success": True,
        "data": {
            "configured": bool(client_id),
            "client_id": client_id,
        },
    }


@router.post("/google")
async def google_login(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    credential = str(payload.get("credential") or "").strip()
    if not credential:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Google credential is required.",
        )
    result = auth_service.login_with_google(db, credential)
    user = result.get("user")
    return {
        "success": True,
        "message": "Google sign-in successful.",
        "data": {
            "access_token": result.get("access_token"),
            "refresh_token": result.get("refresh_token"),
            "token_type": result.get("token_type", "bearer"),
            "user": user,
        },
    }

@router.post("/refresh")
async def refresh_token(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    refresh = (payload.get("refresh_token") or "").strip()
    if not refresh:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Refresh token is required.",
        )
    try:
        result = auth_service.refresh_token_login(db, refresh_token=refresh)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e) or "Invalid refresh token.",
        )
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token.",
        )
    user = result.get("user")
    return {
        "success": True,
        "message": "Token refreshed.",
        "data": {
            "access_token": result.get("access_token"),
            "refresh_token": result.get("refresh_token"),
            "token_type": "bearer",
            "user": _user_to_dict(user) if user else None,
        },
    }


@router.post("/verify-email")
async def verify_email(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    token = (payload.get("token") or payload.get("verification_token") or "").strip()
    email = (payload.get("email") or "").strip()
    if not token:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Verification token is required.",
        )
    user = auth_service.verify_email(db, token=token, email=email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired verification token.",
        )
    return {
        "success": True,
        "message": "Email verified successfully.",
        "data": {"user": _user_to_dict(user)},
    }


@router.post("/request-password-reset")
async def request_password_reset(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    email = (payload.get("email") or "").strip()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email is required.",
        )
    try:
        auth_service.request_password_reset(db, email=email)
    except ValueError:
        pass
    return {
        "success": True,
        "message": (
            "If an account with this email exists, a password reset email has been sent."
        ),
    }


@router.post("/reset-password")
async def reset_password(
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    token = (payload.get("token") or payload.get("reset_token") or "").strip()
    new_password = payload.get("new_password") or payload.get("password")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Reset token is required.",
        )
    if not new_password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="New password is required.",
        )
    ok = auth_service.reset_password(
        db, token=token, new_password=new_password
    )
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired password reset token.",
        )
    return {
        "success": True,
        "message": "Password reset successfully.",
    }


@router.post("/change-password")
async def change_password(
    payload: dict = Body(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    old = payload.get("old_password") or payload.get("current_password")
    new_pw = payload.get("new_password") or payload.get("password")
    if not old or not new_pw:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Current password and new password are required.",
        )
    ok = auth_service.change_password(
        db, user=current_user, old_password=old, new_password=new_pw
    )
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect.",
        )
    return {
        "success": True,
        "message": "Password changed successfully.",
    }


@router.post("/otp/send")
async def send_login_otp(
    request: Request,
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    email_or_phone = (payload.get("email") or payload.get("phone") or "").strip()
    if not email_or_phone:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email or phone number is required.",
        )
    try:
        otp_result = auth_service.send_login_otp(db, identifier=email_or_phone)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e) or "User not found.",
        )
    return {
        "success": True,
        "message": "OTP sent successfully.",
        "data": {
            "otp_expiry_minutes": getattr(otp_result, "expiry_minutes", 10)
            if not isinstance(otp_result, dict)
            else otp_result.get("expiry_minutes", 10)
            if otp_result else 10,
        },
    }


@router.post("/otp/login")
async def login_with_otp(
    request: Request,
    payload: dict = Body(...),
    db: Session = Depends(get_db),
):
    identifier = (payload.get("email") or payload.get("phone") or "").strip()
    otp = (payload.get("otp") or payload.get("code") or "").strip()
    if not identifier or not otp:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email/phone and OTP are required.",
        )
    ip = get_client_ip(request)
    result = auth_service.login_with_otp(
        db, identifier=identifier, otp=otp, ip_address=ip
    )
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired OTP.",
        )
    user = result.get("user")
    return {
        "success": True,
        "message": "OTP login successful.",
        "data": {
            "access_token": result.get("access_token"),
            "refresh_token": result.get("refresh_token"),
            "token_type": "bearer",
            "user": _user_to_dict(user) if user else None,
        },
    }


@router.post("/logout")
async def logout(
    payload: Optional[dict] = Body(default=None),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    refresh = None
    if payload:
        refresh = (payload.get("refresh_token") or "").strip() or None
    try:
        auth_service.logout(db, user=current_user, refresh_token=refresh)
    except Exception:
        pass
    return {
        "success": True,
        "message": "Logged out successfully.",
    }
