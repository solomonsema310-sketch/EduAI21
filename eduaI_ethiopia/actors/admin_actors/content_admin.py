from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_CONTENT_ADMIN


class ContentAdminActor(BaseActor):
    role = ROLE_CONTENT_ADMIN
    role_name = "Content Administrator"

    permissions = {
        "view_all_courses", "review_courses", "approve_courses",
        "reject_courses", "unpublish_any_course",
        "edit_any_course", "delete_any_course",
        "view_all_lessons", "moderate_lessons",
        "view_all_quizzes", "moderate_quizzes",
        "view_all_questions", "moderate_questions",
        "manage_content_categories", "manage_content_tags",
        "manage_curriculum_standards",
        "view_content_analytics",
        "communicate_with_content_creators",
        "communicate_with_teachers",
        "manage_question_bank",
        "view_content_reports",
        "view_all_content_creators",
        "suspend_content_creators",
        "view_notifications", "manage_own_notification_settings",
        "edit_own_profile", "view_own_profile",
    }

    allowed_actions = {
        "list:all_courses", "view:any_course",
        "review:course", "approve:course", "reject:course",
        "unpublish:any_course",
        "edit:any_course", "delete:any_course",
        "list:all_lessons", "moderate:lesson",
        "list:all_quizzes", "moderate:quiz",
        "list:all_questions", "moderate:question",
        "manage:content_categories", "manage:content_tags",
        "manage:curriculum",
        "view:content_analytics",
        "message:content_creators", "message:teachers",
        "manage:question_bank",
        "view:content_reports",
        "list:all_content_creators",
        "suspend:content_creator",
        "view:notifications", "edit:own_notification_settings",
        "edit:profile", "view:profile",
        "publish:any_course", "assign:course_reviewer",
        "download:content_reports",
        "edit:any_lesson", "delete:any_lesson",
        "edit:any_quiz", "delete:any_quiz",
        "edit:any_question", "delete:any_question",
        "search:all_content",
    }

    accessible_resources = {
        "all_courses", "all_lessons",
        "all_quizzes", "all_questions",
        "content_moderation_queue",
        "content_categories", "content_tags",
        "curriculum_standards",
        "content_analytics",
        "content_creators",
        "teachers_content",
        "question_bank",
        "content_reports",
        "review_feedback",
        "own_notifications",
        "own_profile",
        "all_content_media",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.course_service import course_service
        from services.content_service import content_service
        from services.exam_service import exam_service
        all_courses = course_service.course_repo.get_all(db)
        all_lessons = course_service.lesson_repo.get_all(db)
        all_quizzes = exam_service.quiz_repo.get_all(db)
        all_questions = exam_service.question_repo.get_all(db)
        pending_review = sum(
            1 for c in all_courses if getattr(c, "status", "") == "review"
        )
        published = sum(1 for c in all_courses if getattr(c, "is_published", False))
        drafts = sum(
            1 for c in all_courses
            if getattr(c, "status", "") == "draft" or not getattr(c, "is_published", True)
        )
        content_stats = content_service.get_content_stats(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "total_courses": len(all_courses),
            "courses_pending_review": pending_review,
            "published_courses": published,
            "draft_courses": drafts,
            "total_lessons": len(all_lessons),
            "total_quizzes": len(all_quizzes),
            "total_questions": len(all_questions),
            "content_stats": content_stats,
            "moderation_queue_size": pending_review,
            "recommendations": [
                f"Review {pending_review} courses pending approval",
                "Audit published content for quality standards",
                "Communicate with creators about rejected content",
            ],
        }

    def can_approve_courses(self) -> bool:
        return True

    def can_moderate_content(self) -> bool:
        return True
