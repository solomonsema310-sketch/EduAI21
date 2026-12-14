from __future__ import annotations
from typing import Optional, Type
from models.user import User
from actors.base_actor import BaseActor
from utils.constants import (
    ROLE_STUDENT, ROLE_TEACHER, ROLE_PARENT, ROLE_GUEST,
    ROLE_SCHOOL_ADMIN, ROLE_CONTENT_CREATOR,
    ROLE_SYSTEM_ADMIN, ROLE_FINANCE_ADMIN, ROLE_SUPPORT_ADMIN,
    ROLE_EDUCATION_ADMIN, ROLE_CONTENT_ADMIN, ROLE_MARKETING_ADMIN,
    ALL_ROLES,
)
from actors.user_actors.student import StudentActor
from actors.user_actors.teacher import TeacherActor
from actors.user_actors.parent import ParentActor
from actors.user_actors.guest import GuestActor
from actors.user_actors.school_admin import SchoolAdminActor
from actors.user_actors.content_creator import ContentCreatorActor
from actors.admin_actors.system_admin import SystemAdminActor
from actors.admin_actors.content_admin import ContentAdminActor
from actors.admin_actors.education_admin import EducationAdminActor
from actors.admin_actors.finance_admin import FinanceAdminActor
from actors.admin_actors.marketing_admin import MarketingAdminActor
from actors.admin_actors.support_admin import SupportAdminActor


ROLE_ACTOR_MAP: dict[str, Type[BaseActor]] = {
    ROLE_STUDENT: StudentActor,
    ROLE_TEACHER: TeacherActor,
    ROLE_PARENT: ParentActor,
    ROLE_GUEST: GuestActor,
    ROLE_SCHOOL_ADMIN: SchoolAdminActor,
    ROLE_CONTENT_CREATOR: ContentCreatorActor,
    ROLE_SYSTEM_ADMIN: SystemAdminActor,
    ROLE_CONTENT_ADMIN: ContentAdminActor,
    ROLE_EDUCATION_ADMIN: EducationAdminActor,
    ROLE_FINANCE_ADMIN: FinanceAdminActor,
    ROLE_MARKETING_ADMIN: MarketingAdminActor,
    ROLE_SUPPORT_ADMIN: SupportAdminActor,
}


def get_actor_class(role: str) -> Type[BaseActor]:
    role_lower = str(role).lower().strip()
    if role_lower in ROLE_ACTOR_MAP:
        return ROLE_ACTOR_MAP[role_lower]
    for k, v in ROLE_ACTOR_MAP.items():
        if str(k).lower() == role_lower:
            return v
    return GuestActor


def get_actor_for_user(
    user: Optional[User] = None,
    role: Optional[str] = None,
    user_id: Optional[int] = None,
) -> BaseActor:
    if user is not None and role is None:
        role = getattr(user, "role", None)
    if user_id is None and user is not None:
        user_id = getattr(user, "id", None)
    actor_class = get_actor_class(role or ROLE_GUEST)
    return actor_class(user=user, user_id=user_id)


def get_actor(role: str, user_id: Optional[int] = None) -> BaseActor:
    actor_class = get_actor_class(role)
    return actor_class(user_id=user_id)


ROLE_CATEGORIES: dict[str, str] = {
    ROLE_STUDENT: "user",
    ROLE_TEACHER: "user",
    ROLE_PARENT: "user",
    ROLE_CONTENT_CREATOR: "user",
    ROLE_SCHOOL_ADMIN: "user",
    ROLE_SYSTEM_ADMIN: "admin",
    ROLE_CONTENT_ADMIN: "admin",
    ROLE_EDUCATION_ADMIN: "admin",
    ROLE_FINANCE_ADMIN: "admin",
    ROLE_MARKETING_ADMIN: "admin",
    ROLE_SUPPORT_ADMIN: "admin",
    ROLE_GUEST: "guest",
}

ROLE_DISPLAY_NAMES: dict[str, str] = {
    ROLE_STUDENT: "Student",
    ROLE_TEACHER: "Teacher",
    ROLE_PARENT: "Parent",
    ROLE_CONTENT_CREATOR: "Content Creator",
    ROLE_SCHOOL_ADMIN: "School Administrator",
    ROLE_SYSTEM_ADMIN: "System Administrator",
    ROLE_CONTENT_ADMIN: "Content Administrator",
    ROLE_EDUCATION_ADMIN: "Education Administrator",
    ROLE_FINANCE_ADMIN: "Finance Administrator",
    ROLE_MARKETING_ADMIN: "Marketing Administrator",
    ROLE_SUPPORT_ADMIN: "Support Administrator",
    ROLE_GUEST: "Guest",
}


def get_all_roles() -> list[str]:
    return list(ALL_ROLES)


def get_role_display_name(role: str) -> str:
    return ROLE_DISPLAY_NAMES.get(str(role).lower().strip(), str(role).title())


def get_role_category(role: str) -> str:
    return ROLE_CATEGORIES.get(str(role).lower().strip(), "user")


class ActorFactory:
    ROLE_ACTOR_MAP = ROLE_ACTOR_MAP
    get_actor = staticmethod(get_actor)
    get_actor_for_user = staticmethod(get_actor_for_user)
    get_actor_class = staticmethod(get_actor_class)
    get_all_roles = staticmethod(get_all_roles)
    get_role_display_name = staticmethod(get_role_display_name)
    get_role_category = staticmethod(get_role_category)


__all__ = [
    "BaseActor",
    "ROLE_ACTOR_MAP",
    "ActorFactory",
    "get_actor_class",
    "get_actor_for_user",
    "get_actor",
    "get_all_roles",
    "get_role_display_name",
    "get_role_category",
]
