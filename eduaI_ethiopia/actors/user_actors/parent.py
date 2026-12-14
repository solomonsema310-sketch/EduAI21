from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_PARENT


class ParentActor(BaseActor):
    role = ROLE_PARENT
    role_name = "Parent"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_children_profiles", "view_children_progress",
        "view_child_progress", "view_child_grades", "pay_child_fees",
        "view_children_grades", "view_children_attendance",
        "view_children_courses",
        "enroll_children_in_courses",
        "pay_for_children_courses",
        "communicate_with_teachers",
        "view_children_notifications_summary",
        "view_own_payment_history",
        "view_children_analytics_reports",
        "receive_child_progress_alerts",
        "link_child_account", "unlink_child_account",
        "view_notifications", "manage_own_notification_settings",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "view:child_profile", "view:child_progress",
        "view:child_grades", "view:child_attendance",
        "view:child_courses",
        "create:child_enrollment",
        "pay:child_course_fees",
        "create:message_to_teachers",
        "view:child_notifications",
        "view:own_payments",
        "view:child_analytics",
        "link:child_account", "unlink:child_account",
        "view:notifications", "edit:own_notification_settings",
        "list:linked_children",
    }

    accessible_resources = {
        "own_profile",
        "linked_children_profiles",
        "linked_children_courses",
        "linked_children_grades",
        "linked_children_progress",
        "linked_children_attendance",
        "linked_children_analytics",
        "teachers_of_linked_children",
        "own_payments",
        "payments_for_linked_children",
        "own_notifications",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        user_id = self._user_id
        from services.user_service import user_service
        children = user_service.get_children(db, user_id) if user_id else []
        children_summaries = []
        total_enrolled_courses = 0
        avg_progress = 0.0
        for child in children:
            child_id = getattr(child, "id", None)
            from services.course_service import course_service
            from services.analytics_service import analytics_service
            child_enrollments = (
                course_service.get_user_enrollments(db, child_id) if child_id else []
            )
            progress = (
                analytics_service.get_student_progress(db, child_id) if child_id else {}
            )
            overall = float(progress.get("overall_progress", 0.0) or 0.0)
            avg_progress += overall
            total_enrolled_courses += len(child_enrollments)
            children_summaries.append({
                "child_id": child_id,
                "child_name": getattr(child, "full_name", None) or getattr(child, "username", None),
                "child_grade_level": getattr(child, "grade_level", None),
                "total_enrollments": len(child_enrollments),
                "overall_progress_percent": overall,
            })
        num_children = len(children)
        if num_children > 0:
            avg_progress /= num_children
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": user_id,
            "total_linked_children": num_children,
            "total_children_enrollments": total_enrolled_courses,
            "average_children_progress_percent": round(avg_progress, 2),
            "children": children_summaries,
            "recommendations": [
                "Review each child's progress report weekly",
                "Encourage consistent daily learning time",
                "Communicate with teachers about any concerns",
            ],
        }

    def is_parent_of_child(self, child_parent_id: int | None) -> bool:
        uid = int(self._user_id or 0)
        return child_parent_id is not None and uid == int(child_parent_id)

    def can_view_child_data(self, child_parent_id: int | None) -> bool:
        return self.is_parent_of_child(child_parent_id)

    def can_enroll_child(self, child_parent_id: int | None) -> bool:
        return self.is_parent_of_child(child_parent_id)
