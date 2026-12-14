from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_EDUCATION_ADMIN


class EducationAdminActor(BaseActor):
    role = ROLE_EDUCATION_ADMIN
    role_name = "Education Administrator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_all_teachers", "view_all_students",
        "view_all_schools", "manage_schools",
        "view_all_courses", "view_all_lessons",
        "view_curriculum_data", "manage_curriculum",
        "view_education_analytics",
        "view_teacher_performance",
        "view_student_performance",
        "generate_education_reports",
        "manage_grade_levels", "manage_subjects",
        "manage_academic_terms",
        "approve_teacher_certifications",
        "issue_certificate", "issue_certificates",
        "view_notifications", "manage_own_notification_settings",
        "view_all_enrollments",
        "communicate_with_school_admins",
        "communicate_with_teachers",
        "set_educational_standards",
        "manage_exam_schedules",
        "view_national_benchmarks",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "list:all_teachers", "view:any_teacher",
        "list:all_students", "view:any_student",
        "list:all_schools", "manage:school",
        "list:all_courses", "view:any_course",
        "list:all_lessons", "view:any_lesson",
        "view:curriculum", "manage:curriculum",
        "view:education_analytics",
        "view:teacher_performance",
        "view:student_performance",
        "generate:education_report",
        "manage:grade_levels", "manage:subjects",
        "manage:academic_terms",
        "approve:teacher_certification",
        "view:notifications", "edit:own_notification_settings",
        "list:all_enrollments", "view:any_enrollment",
        "message:school_admins", "message:teachers",
        "set:educational_standards",
        "manage:exam_schedules",
        "view:national_benchmarks",
        "download:education_reports",
        "list:school_admins",
        "create:school_account",
        "edit:school_settings",
    }

    accessible_resources = {
        "own_profile",
        "all_teachers", "all_students",
        "all_schools", "school_admins",
        "all_courses", "all_lessons",
        "curriculum_data",
        "education_analytics",
        "teacher_performance_data",
        "student_performance_data",
        "education_reports",
        "grade_levels_config",
        "subjects_config",
        "academic_terms",
        "teacher_certifications",
        "all_enrollments",
        "educational_standards",
        "exam_schedules",
        "national_benchmarks",
        "own_notifications",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.user_service import user_service
        from services.analytics_service import analytics_service
        from services.course_service import course_service
        all_users = user_service.user_repo.get_all(db)
        teachers = [u for u in all_users if getattr(u, "role", "") == "teacher"]
        students = [u for u in all_users if getattr(u, "role", "") == "student"]
        schools_set = {
            getattr(u, "school", None) for u in all_users
            if getattr(u, "school", None)
        }
        schools = {s for s in schools_set if s}
        all_courses = course_service.course_repo.get_all(db)
        all_enrollments = course_service.enrollment_repo.get_all(db)
        completed_enrollments = sum(
            1 for e in all_enrollments
            if getattr(e, "status", "") == "completed"
        )
        platform = analytics_service.get_platform_dashboard(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "total_schools": len(schools),
            "total_teachers": len(teachers),
            "total_students": len(students),
            "active_teachers": sum(1 for t in teachers if getattr(t, "is_active", True)),
            "active_students": sum(1 for s in students if getattr(s, "is_active", True)),
            "total_courses": len(all_courses),
            "total_enrollments": len(all_enrollments),
            "completed_enrollments": completed_enrollments,
            "completion_rate_percent": (
                round((completed_enrollments / len(all_enrollments)) * 100.0, 2)
                if all_enrollments else 0.0
            ),
            "platform_overview": platform,
            "recommendations": [
                "Review national performance trends quarterly",
                "Ensure curriculum alignment across all schools",
                "Support schools with low performance metrics",
            ],
        }

    def can_manage_schools(self) -> bool:
        return True

    def can_view_analytics(self) -> bool:
        return True

    def can_view_education_analytics(self) -> bool:
        return True
