from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_SYSTEM_ADMIN


class SystemAdminActor(BaseActor):
    role = ROLE_SYSTEM_ADMIN
    role_name = "System Administrator"

    permissions = {
        "*", "view_users", "access_all_data", "view_analytics", "manage_users",
    }
    allowed_actions = {"*"}
    accessible_resources = {"*"}

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.analytics_service import analytics_service
        from services.user_service import user_service
        from services.payment_service import payment_service
        dashboard = analytics_service.get_platform_dashboard(db)
        payment_summary = payment_service.get_payment_summary(db)
        all_users = user_service.user_repo.get_all(db)
        suspended = sum(1 for u in all_users if getattr(u, "is_suspended", False))
        unverified = sum(1 for u in all_users if not getattr(u, "is_verified", True))
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "is_super_admin": True,
            "platform_dashboard": dashboard,
            "payment_summary": payment_summary,
            "total_suspended_users": suspended,
            "total_unverified_users": unverified,
            "system_health_percent": dashboard.get("platform_health_percent", 90.0),
            "critical_actions": [
                "Review pending content moderation",
                "Check for failed payment processing",
                "Review system error logs",
            ],
            "recommendations": [
                "Perform regular system backups",
                "Review and update user roles periodically",
                "Monitor platform performance metrics",
                "Check security audit logs regularly",
            ],
        }

    def is_system_admin(self) -> bool:
        return True

    def can_manage_roles(self) -> bool:
        return True

    def can_manage_all_users(self) -> bool:
        return True
