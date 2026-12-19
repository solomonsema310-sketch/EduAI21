from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_TEACHER


class TeacherActor(BaseActor):
    role = ROLE_TEACHER
    role_name = "Teacher"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "create_course", "edit_course", "delete_course", "grade_quizzes",
        "publish_course", "create_exam", "edit_exam", "create_content", "view_analytics",
        "edit_own_course", "delete_own_course",
        "publish_own_course", "manage_own_course_content",
        "create_lesson", "edit_own_lesson", "delete_own_lesson",
        "create_quiz", "edit_own_quiz", "delete_own_quiz",
        "create_question", "edit_own_question",
        "view_enrolled_students", "grade_submissions",
        "view_own_course_analytics", "view_student_progress",
        "communicate_with_students",
        "issue_certificates",
        "view_own_payment_history", "view_earnings",
        "use_question_generator", "use_content_improvement_tools",
        "view_notifications", "manage_own_notification_settings",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "create:course", "edit:own_course", "delete:own_course",
        "publish:own_course", "manage:own_course_content",
        "create:lesson", "edit:own_lesson", "delete:own_lesson",
        "create:quiz", "edit:own_quiz", "delete:own_quiz",
        "create:question", "edit:own_question",
        "view:enrolled_students", "grade:submissions",
        "view:own_course_analytics", "view:student_progress",
        "create:message_to_students",
        "issue:certificate",
        "view:own_payments", "view:earnings",
        "use:question_generator", "use:content_tools",
        "view:notifications", "edit:own_notification_settings",
        "list:own_courses", "view:own_course",
        "submit:course_for_review",
        "view:own_lesson", "view:own_quiz",
    }

    accessible_resources = {
        "own_profile", "own_courses", "own_lessons",
        "own_quizzes", "own_questions",
        "enrolled_students_in_own_courses",
        "student_submissions_for_own_courses",
        "own_course_analytics", "own_earnings",
        "own_payments", "own_notifications",
        "question_generator", "content_improvement_tools",
        "students_in_own_courses",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        user_id = self._user_id
        from services.course_service import course_service
        courses = []
        total_students = 0
        total_lessons = 0
        total_quizzes = 0
        if user_id:
            all_courses = course_service.course_repo.get_all(db)
            courses = [
                c for c in all_courses
                if getattr(c, "teacher_id", None) == user_id
                or getattr(c, "created_by", None) == user_id
            ]
            total_students = sum(
                int(getattr(c, "enrollment_count", 0) or 0) for c in courses
            )
            total_lessons = sum(
                int(getattr(c, "total_lessons", 0) or 0) for c in courses
            )
            total_quizzes = sum(
                int(getattr(c, "total_quizzes", 0) or 0) for c in courses
            )
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": user_id,
            "total_courses": len(courses),
            "published_courses": sum(
                1 for c in courses if getattr(c, "is_published", False)
            ),
            "draft_courses": sum(
                1 for c in courses if not getattr(c, "is_published", True)
            ),
            "total_enrolled_students": total_students,
            "total_lessons": total_lessons,
            "total_quizzes": total_quizzes,
            "recent_courses": courses[:5],
            "recommendations": [
                "Add more interactive lessons to boost engagement",
                "Review student submissions that need grading",
                "Consider creating new courses in high-demand subjects",
            ],
        }

    def can_create_course(self) -> bool:
        return True

    def is_teacher_of_course(self, course_teacher_id: int | None, course_created_by: int | None = None) -> bool:
        uid = int(self._user_id or 0)
        if course_teacher_id is not None and uid == int(course_teacher_id):
            return True
        if course_created_by is not None and uid == int(course_created_by):
            return True
        return False

    def can_edit_course(self, course_teacher_id: int | None, course_created_by: int | None = None) -> bool:
        return self.is_teacher_of_course(course_teacher_id, course_created_by)

    def can_grade_submission(self, course_teacher_id: int | None) -> bool:
        return self.is_teacher_of_course(course_teacher_id)
