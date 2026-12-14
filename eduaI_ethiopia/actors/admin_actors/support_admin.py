from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_SUPPORT_ADMIN


class SupportAdminActor(BaseActor):
    role = ROLE_SUPPORT_ADMIN
    role_name = "Support Administrator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_all_users", "view_any_user_profile",
        "suspend_users", "unsuspend_users",
        "reset_user_password", "reset_user_passwords",
        "verify_user_emails_manually",
        "deactivate_users", "activate_users",
        "view_all_support_tickets",
        "manage_support_tickets",
        "respond_to_support_tickets",
        "assign_support_tickets",
        "escalate_support_tickets",
        "close_support_tickets",
        "communicate_with_any_user",
        "view_user_payment_history",
        "initiate_refunds_for_support",
        "view_user_login_history",
        "view_support_reports",
        "manage_support_knowledge_base",
        "create_faq_entries",
        "manage_faq_entries",
        "view_notifications", "manage_own_notification_settings",
        "view_user_notifications_as_user",
        "ban_users_temporarily",
        "warn_users",
        "view_moderation_queue",
        "moderate_user_generated_content",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "list:all_users", "view:any_user",
        "suspend:user", "unsuspend:user",
        "reset:user_password",
        "verify:user_email",
        "deactivate:user", "activate:user",
        "list:all_support_tickets", "view:any_support_ticket",
        "manage:support_ticket", "respond:support_ticket",
        "assign:support_ticket", "escalate:support_ticket",
        "close:support_ticket",
        "create:support_ticket", "reopen:support_ticket",
        "message:any_user",
        "view:any_user_payments",
        "initiate:support_refund",
        "view:user_login_history",
        "view:support_reports",
        "manage:knowledge_base",
        "create:faq", "manage:faq",
        "view:notifications", "edit:own_notification_settings",
        "view:user_notifications",
        "temporary_ban:user",
        "warn:user",
        "view:moderation_queue",
        "moderate:user_content",
        "create:user_account_by_support",
        "edit:user_contact_info",
        "link:parent_child_accounts",
        "unlink:parent_child_accounts",
        "download:support_reports",
    }

    accessible_resources = {
        "own_profile",
        "all_users", "all_user_profiles",
        "user_account_controls",
        "all_support_tickets",
        "support_ticket_management",
        "user_messaging",
        "user_payment_records_for_support",
        "support_refund_initiation",
        "user_login_history",
        "support_reports",
        "knowledge_base",
        "faq_entries",
        "own_notifications",
        "user_notification_view",
        "user_moderation",
        "moderation_queue",
        "user_generated_content",
        "parent_child_account_links",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.user_service import user_service
        from services.analytics_service import analytics_service
        all_users = user_service.user_repo.get_all(db)
        total_users = len(all_users)
        suspended = sum(1 for u in all_users if getattr(u, "is_suspended", False))
        inactive = sum(1 for u in all_users if not getattr(u, "is_active", True))
        unverified = sum(1 for u in all_users if not getattr(u, "is_verified", True))
        platform = analytics_service.get_platform_dashboard(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "total_users": total_users,
            "suspended_users": suspended,
            "inactive_users": inactive,
            "unverified_users": unverified,
            "open_tickets": 0,
            "pending_user_requests": unverified + suspended,
            "average_first_response_minutes": 0.0,
            "ticket_resolution_rate_percent": 0.0,
            "platform_overview": platform,
            "urgent_actions": [
                f"Review {unverified} unverified accounts",
                f"Review {suspended} suspended users",
            ] if (unverified + suspended) > 0 else [],
            "recommendations": [
                "Clear pending support tickets daily",
                "Update FAQ with common user questions",
                "Monitor user-reported content issues",
                "Review accounts with multiple failed logins",
            ],
        }

    def can_manage_user_accounts(self) -> bool:
        return True

    def can_manage_support_tickets(self) -> bool:
        return True

    def can_view_user_sensitive_data(self) -> bool:
        return True
