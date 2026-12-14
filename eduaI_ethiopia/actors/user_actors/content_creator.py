from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_CONTENT_CREATOR


class ContentCreatorActor(BaseActor):
    role = ROLE_CONTENT_CREATOR
    role_name = "Content Creator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "create_content",
        "create_course", "edit_own_course", "delete_own_course",
        "manage_own_course_content",
        "create_lesson", "edit_own_lesson", "delete_own_lesson",
        "create_quiz", "edit_own_quiz", "delete_own_quiz",
        "create_question", "edit_own_question",
        "submit_course_for_review",
        "view_course_review_status",
        "view_review_feedback",
        "view_own_course_analytics",
        "use_question_generator",
        "use_content_improvement_tools",
        "use_content_translation",
        "create_learning_materials",
        "upload_content_media",
        "view_own_course_enrollments",
        "communicate_with_content_admin",
        "view_notifications", "manage_own_notification_settings",
        "view_own_content_stats",
        "download_own_content_reports",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "create:course", "edit:own_course", "delete:own_course",
        "manage:own_course_content",
        "create:lesson", "edit:own_lesson", "delete:own_lesson",
        "create:quiz", "edit:own_quiz", "delete:own_quiz",
        "create:question", "edit:own_question",
        "submit:course_for_review",
        "view:course_review_status",
        "view:review_feedback",
        "view:own_course_analytics",
        "use:question_generator",
        "use:content_improvement_tools",
        "use:content_translation",
        "create:learning_material",
        "upload:content_media",
        "view:own_course_enrollments",
        "message:content_admin",
        "view:notifications", "edit:own_notification_settings",
        "view:own_content_stats",
        "download:own_content_reports",
        "list:own_courses", "view:own_course",
        "list:own_lessons", "list:own_quizzes",
        "generate:lesson_outline",
        "generate:questions_for_content",
    }

    accessible_resources = {
        "own_profile",
        "own_courses", "own_lessons",
        "own_quizzes", "own_questions",
        "own_course_analytics",
        "own_course_enrollments",
        "own_content_stats",
        "question_generator",
        "content_improvement_tools",
        "content_translation_service",
        "media_upload_area",
        "course_review_submissions",
        "review_feedback",
        "own_notifications",
        "content_templates",
        "learning_materials_library",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        user_id = self._user_id
        from services.course_service import course_service
        from services.content_service import content_service
        from services.exam_service import exam_service
        courses = []
        lessons = []
        quizzes = []
        total_enrollments = 0
        if user_id:
            all_c = course_service.course_repo.get_all(db)
            courses = [
                c for c in all_c
                if int(getattr(c, "created_by", 0) or 0) == int(user_id)
            ]
            total_enrollments = sum(
                int(getattr(c, "enrollment_count", 0) or 0) for c in courses
            )
            all_l = course_service.lesson_repo.get_all(db)
            course_ids = {int(getattr(c, "id", 0) or 0) for c in courses}
            lessons = [
                l for l in all_l
                if int(getattr(l, "course_id", 0) or 0) in course_ids
            ]
            all_q = exam_service.quiz_repo.get_all(db)
            quizzes = [
                q for q in all_q
                if int(getattr(q, "created_by", 0) or 0) == int(user_id)
                or (int(getattr(q, "course_id", 0) or 0) in course_ids)
            ]
        content_stats = content_service.get_content_stats(db, creator_id=user_id)
        published = sum(1 for c in courses if getattr(c, "is_published", False))
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": user_id,
            "total_courses": len(courses),
            "published_courses": published,
            "draft_courses": len(courses) - published,
            "in_review_courses": sum(
                1 for c in courses if getattr(c, "status", "") == "review"
            ),
            "total_lessons": len(lessons),
            "total_quizzes": len(quizzes),
            "total_enrollments": total_enrollments,
            "content_stats": content_stats,
            "recent_courses": courses[:5],
            "recommendations": [
                "Submit draft courses for content review",
                "Use AI tools to generate quiz questions faster",
                "Add Amharic translations for wider reach",
            ],
        }

    def is_creator_of_course(self, course_created_by: int | None) -> bool:
        uid = int(self._user_id or 0)
        return course_created_by is not None and uid == int(course_created_by)
