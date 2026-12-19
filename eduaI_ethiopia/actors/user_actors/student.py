from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_STUDENT


class StudentActor(BaseActor):
    role = ROLE_STUDENT
    role_name = "Student"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_courses",
        "view_own_enrollments", "enroll_courses",
        "view_course_content", "access_lessons",
        "take_quizzes", "view_own_grades",
        "view_own_analytics", "submit_assignments",
        "view_own_payments", "view_analytics",
        "use_ai_tutor", "download_certificates",
        "send_messages", "view_notifications",
        "manage_own_notification_settings",
        "view_own_payment_history",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "view:own_enrollments", "create:enrollment",
        "view:course_content", "view:lesson",
        "create:quiz_attempt", "view:own_grades",
        "view:own_analytics", "create:submission",
        "use:ai_tutor", "download:certificate",
        "create:message", "view:notifications",
        "edit:own_notification_settings",
        "view:own_payments",
        "list:courses", "view:public_course",
        "view:featured_courses", "search:courses",
    }

    accessible_resources = {
        "own_profile", "own_enrollments",
        "enrolled_courses", "public_courses",
        "featured_courses", "own_grades",
        "own_analytics", "own_notifications",
        "own_payments", "ai_tutor",
        "lessons_in_enrolled_courses",
        "quizzes_in_enrolled_courses",
        "assignments_in_enrolled_courses",
        "certificates_for_completed_courses",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        user_id = self._user_id
        from services.analytics_service import analytics_service
        from services.course_service import course_service
        enrollments = (
            course_service.get_user_enrollments(db, user_id)
            if user_id else []
        )
        total_enrolled = len(enrollments)
        completed = sum(
            1 for e in enrollments
            if getattr(e, "status", "") == "completed"
        )
        in_progress = sum(
            1 for e in enrollments
            if getattr(e, "status", "") == "in_progress"
        )
        progress_data = (
            analytics_service.get_student_progress(db, user_id)
            if user_id else {}
        )
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": user_id,
            "total_enrollments": total_enrolled,
            "completed_courses": completed,
            "in_progress_courses": in_progress,
            "progress_summary": progress_data,
            "recent_enrollments": enrollments[:5],
            "recommendations": [
                "Complete your daily learning goal",
                "Try the AI tutor for personalized help",
                "Practice quizzes to reinforce concepts",
            ],
        }

    def can_view_course(self, course_id: int, enrollment_course_ids: set | None = None) -> bool:
        if enrollment_course_ids is not None:
            return int(course_id) in enrollment_course_ids
        return True

    def can_enroll(self) -> bool:
        return True

    def can_view_own_grades(self) -> bool:
        return True

    def can_submit_quiz(self, quiz_course_id: int, enrollment_course_ids: set | None = None) -> bool:
        return self.can_view_course(quiz_course_id, enrollment_course_ids)
