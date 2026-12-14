from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_MARKETING_ADMIN


class MarketingAdminActor(BaseActor):
    role = ROLE_MARKETING_ADMIN
    role_name = "Marketing Administrator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_platform_analytics",
        "manage_marketing_campaigns",
        "create_coupons", "manage_coupons",
        "manage_featured_courses",
        "manage_course_promotions",
        "manage_discounts",
        "view_marketing_reports",
        "view_user_acquisition_data",
        "manage_referral_programs",
        "manage_affiliate_programs",
        "send_marketing_notifications",
        "send_promotional_emails",
        "manage_email_lists",
        "manage_marketing_content",
        "view_conversion_funnel_data",
        "a_b_test_marketing_content",
        "manage_landing_pages",
        "view_notifications", "manage_own_notification_settings",
        "manage_social_media_integrations",
        "view_user_demographics",
        "manage_loyalty_programs",
        "manage_banners_and_ads",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "view:platform_analytics",
        "manage:campaigns", "create:campaign", "edit:campaign",
        "create:coupon", "manage:coupon",
        "manage:featured_courses",
        "manage:course_promotions",
        "manage:discounts",
        "view:marketing_reports",
        "view:user_acquisition",
        "manage:referral_program",
        "manage:affiliate_program",
        "send:marketing_notification",
        "send:promotional_email",
        "manage:email_lists",
        "manage:marketing_content",
        "view:conversion_funnel",
        "run:ab_test",
        "manage:landing_pages",
        "view:notifications", "edit:own_notification_settings",
        "manage:social_integrations",
        "view:user_demographics",
        "manage:loyalty_program",
        "manage:banners", "manage:ads",
        "list:all_courses_for_promotion",
        "view:any_course_for_marketing",
        "set:course_is_featured",
        "view:marketing_campaign_performance",
        "download:marketing_reports",
    }

    accessible_resources = {
        "own_profile",
        "platform_analytics",
        "marketing_campaigns",
        "coupons_for_marketing",
        "featured_courses_list",
        "course_promotions",
        "discounts",
        "marketing_reports",
        "user_acquisition_data",
        "referral_programs",
        "affiliate_programs",
        "marketing_notification_sender",
        "promotional_email_sender",
        "email_lists",
        "marketing_content",
        "conversion_funnel_data",
        "ab_testing_tools",
        "landing_pages",
        "own_notifications",
        "social_media_integrations",
        "user_demographics",
        "loyalty_programs",
        "banners_and_ads",
        "all_courses_for_promotion",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.analytics_service import analytics_service
        from services.course_service import course_service
        dashboard = analytics_service.get_platform_dashboard(db)
        featured = course_service.get_featured_courses(db, limit=10)
        all_courses = course_service.course_repo.get_all(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "total_users": dashboard.get("total_users", 0),
            "total_enrollments": dashboard.get("total_enrollments", 0),
            "total_courses": len(all_courses),
            "featured_courses_count": len(featured),
            "active_campaigns": 0,
            "active_coupons": 0,
            "user_growth_30d_percent": 0.0,
            "conversion_rate_percent": 0.0,
            "top_featured_courses": featured,
            "recommendations": [
                "Create back-to-school promotion campaign",
                "Run A/B tests on landing page copy",
                "Analyze top-performing courses for promotion",
                "Set up referral program incentives",
            ],
        }

    def can_manage_coupons(self) -> bool:
        return True

    def can_manage_promotions(self) -> bool:
        return True
