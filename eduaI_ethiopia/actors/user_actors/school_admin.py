from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_SCHOOL_ADMIN


class SchoolAdminActor(BaseActor):
    role = ROLE_SCHOOL_ADMIN
    role_name = "School Administrator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "manage_school", "manage_school_settings",
        "manage_teachers_in_school",
        "manage_students_in_school",
        "manage_courses_in_school",
        "view_school_analytics",
        "view_teacher_analytics",
        "view_student_analytics",
        "create_teacher_accounts",
        "create_student_accounts",
        "suspend_users_in_school",
        "activate_users_in_school",
        "view_all_enrollments_in_school",
        "communicate_with_school_users",
        "manage_school_notifications",
        "view_school_payments",
        "create_coupons_for_school",
        "view_notifications", "manage_own_notification_settings",
        "manage_school_classes_sections",
        "create_school_terms_semesters",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "edit:school_settings",
        "manage:school_teachers", "manage:school_students",
        "manage:school_courses",
        "view:school_analytics", "view:teacher_analytics",
        "view:student_analytics",
        "create:teacher_account", "create:student_account",
        "suspend:school_user", "activate:school_user",
        "view:all_school_enrollments",
        "send:school_announcements",
        "manage:school_notification_settings",
        "view:school_payments",
        "create:school_coupon",
        "view:notifications", "edit:own_notification_settings",
        "manage:school_classes", "create:school_term",
        "list:school_teachers", "list:school_students",
        "list:school_courses",
        "view:school_course", "edit:school_course",
        "assign:teacher_to_course",
    }

    accessible_resources = {
        "own_profile",
        "school_settings",
        "school_teachers",
        "school_students",
        "school_courses",
        "school_enrollments",
        "school_analytics",
        "teacher_analytics_in_school",
        "student_analytics_in_school",
        "school_payments",
        "school_coupons",
        "school_notifications",
        "classes_and_sections_in_school",
        "terms_and_semesters",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        user_id = self._user_id
        from services.user_service import user_service
        from services.course_service import course_service
        from services.analytics_service import analytics_service
        all_users = user_service.user_repo.get_all(db)
        school = None
        if user_id:
            admin_user = user_service.user_repo.get_by_id(db, user_id)
            school = getattr(admin_user, "school", None) if admin_user else None
        school_users = (
            [u for u in all_users if getattr(u, "school", None) == school]
            if school else []
        )
        students = [u for u in school_users if getattr(u, "role", "") == "student"]
        teachers = [u for u in school_users if getattr(u, "role", "") == "teacher"]
        all_courses = course_service.course_repo.get_all(db)
        school_course_count = 0
        total_enrollments = 0
        for c in all_courses:
            t_id = getattr(c, "teacher_id", None)
            if t_id is not None:
                for t in teachers:
                    if int(t_id) == int(getattr(t, "id", 0)):
                        school_course_count += 1
                        total_enrollments += int(getattr(c, "enrollment_count", 0) or 0)
                        break
        dashboard = analytics_service.get_platform_dashboard(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": user_id,
            "school": school,
            "total_school_users": len(school_users),
            "total_students": len(students),
            "total_teachers": len(teachers),
            "total_school_courses": school_course_count,
            "total_course_enrollments": total_enrollments,
            "active_students": sum(1 for s in students if getattr(s, "is_active", True)),
            "active_teachers": sum(1 for t in teachers if getattr(t, "is_active", True)),
            "recommendations": [
                "Review weekly attendance and progress reports",
                "Ensure all teachers have published their courses",
                "Schedule regular parent-teacher meetings",
            ],
        }

    def is_school_of_user(self, user_school: str | None, admin_school: str | None) -> bool:
        if user_school is None or admin_school is None:
            return False
        return str(user_school).strip().lower() == str(admin_school).strip().lower()
