from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_GUEST


class GuestActor(BaseActor):
    role = ROLE_GUEST
    role_name = "Guest"

    permissions = {
        "view_public_courses", "search_courses",
        "browse", "register",
        "view_platform_info", "browse_featured_courses",
        "view_landing_page",
        "register_account", "request_password_reset",
        "submit_support_ticket_pre_login",
        "view_faq", "view_terms_of_service",
        "view_privacy_policy",
    }

    allowed_actions = {
        "list:public_courses", "view:public_course",
        "search:courses",
        "view:featured_courses",
        "view:platform_info",
        "view:landing_page",
        "create:user_account",
        "request:password_reset",
        "create:support_ticket",
        "view:faq", "view:terms", "view:privacy_policy",
        "view:about_us", "view:contact",
    }

    accessible_resources = {
        "public_courses",
        "featured_courses",
        "platform_pages",
        "authentication_endpoints",
        "public_faq",
        "terms_of_service",
        "privacy_policy",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.course_service import course_service
        featured = course_service.get_featured_courses(db, limit=6)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "is_authenticated": False,
            "featured_courses": featured,
            "call_to_action": "Create an account to get started with your learning journey",
            "recommendations": [
                "Explore our featured courses above",
                "Sign up as a student to enroll and track progress",
                "Contact us if you have any questions",
            ],
        }

    @property
    def is_authenticated(self) -> bool:
        return False

    def can_enroll(self) -> bool:
        return False

    def is_guest(self) -> bool:
        return True


Guest = GuestActor
