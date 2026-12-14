from typing import Optional, Type, TypeVar, List
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database.connection import get_db
from services.auth_service import AuthService
from actors.actor_factory import get_actor_for_user, ROLE_ACTOR_MAP
from actors.base_actor import BaseActor
from config.settings import settings


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login",
    auto_error=False,
)

auth_service = AuthService()
T = TypeVar("T", bound=BaseActor)


def get_current_user(
    token: Optional[str] = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required: missing access token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = auth_service.get_current_user_from_token(db, token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired authentication token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is deactivated. Please contact support.",
        )
    if user.is_suspended:
        reason = f" Suspension reason: {user.suspension_reason}" if user.suspension_reason else ""
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Account has been suspended.{reason}",
        )
    if user.locked_until and user.locked_until > user.locked_until.__class__(
        user.locked_until.timestamp() - 0
    ) if hasattr(user.locked_until, "timestamp") else False:
        pass
    return user


def get_optional_current_user(
    token: Optional[str] = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    if not token:
        return None
    try:
        user = auth_service.get_current_user_from_token(db, token)
        if user and user.is_active and not user.is_suspended:
            return user
    except Exception:
        return None
    return None


def get_current_actor(
    user=Depends(get_current_user),
) -> BaseActor:
    return get_actor_for_user(user)


def get_optional_actor(
    user=Depends(get_optional_current_user),
) -> BaseActor:
    if user is None:
        from actors.user_actors.guest import GuestActor
        return GuestActor()
    return get_actor_for_user(user)


class RequireRole:
    def __init__(self, *roles: str):
        self.allowed_roles = set(roles)

    def __call__(self, user=Depends(get_current_user)):
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authentication required.",
            )
        if user.role not in self.allowed_roles:
            allowed = ", ".join(sorted(self.allowed_roles))
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Access denied: role '{user.role}' is not allowed. "
                    f"Required roles: {allowed}."
                ),
            )
        return user


class RequirePermission:
    def __init__(self, permission: str):
        self.required_permission = permission

    def __call__(self, actor: BaseActor = Depends(get_current_actor)):
        if not actor.has_permission(self.required_permission):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Access denied: permission '{self.required_permission}' is required."
                ),
            )
        return actor


def require_any_permission(*permissions: str):
    required = set(permissions)

    def _check(actor: BaseActor = Depends(get_current_actor)):
        user_perms = set(actor.get_permissions())
        if not (required & user_perms):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Access denied: one of the following permissions is required: "
                    f"{', '.join(sorted(required))}."
                ),
            )
        return actor

    return _check


class RequireActorClass:
    def __init__(self, actor_class: Type[T]):
        self.actor_class = actor_class

    def __call__(self, actor: BaseActor = Depends(get_current_actor)) -> T:
        if not isinstance(actor, self.actor_class):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Access denied: {self.actor_class.__name__} role required."
                ),
            )
        return actor


def require_admin_access(actor: BaseActor = Depends(get_current_actor)) -> BaseActor:
    if not actor.can_access_admin_panel():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrative access required.",
        )
    return actor


def get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    real_ip = request.headers.get("X-Real-IP")
    if real_ip:
        return real_ip
    client_host = getattr(request.client, "host", None)
    return client_host or "127.0.0.1"


def audit_log(activity: str, details: Optional[dict] = None):
    def _decorator(func):
        def _wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return _wrapper
    return _decorator


def is_admin_role(role: Optional[str]) -> bool:
    if not role:
        return False
    return role in {
        "system_admin",
        "content_admin",
        "education_admin",
        "finance_admin",
        "marketing_admin",
        "support_admin",
    }


def get_user_ip(request: Request) -> str:
    return get_client_ip(request)


__all__ = [
    "oauth2_scheme",
    "auth_service",
    "get_current_user",
    "get_optional_current_user",
    "get_current_actor",
    "get_optional_actor",
    "RequireRole",
    "RequirePermission",
    "require_any_permission",
    "RequireActorClass",
    "require_admin_access",
    "get_client_ip",
    "get_user_ip",
    "is_admin_role",
]
