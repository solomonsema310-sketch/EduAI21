from __future__ import annotations
from typing import Any
from sqlalchemy.orm import Session
from actors.base_actor import BaseActor
from utils.constants import ROLE_FINANCE_ADMIN


class FinanceAdminActor(BaseActor):
    role = ROLE_FINANCE_ADMIN
    role_name = "Finance Administrator"

    permissions = {
        "view_own_profile", "edit_own_profile",
        "view_all_payments", "manage_payments", "view_all_transactions",
        "view_all_invoices", "manage_invoices", "generate_invoice",
        "issue_refunds", "process_refund", "confirm_payments",
        "fail_payments_manually",
        "view_all_subscriptions", "manage_subscriptions",
        "create_coupons", "manage_coupons", "deactivate_coupons",
        "view_payment_analytics",
        "generate_financial_reports",
        "export_financial_data",
        "manage_payment_gateways",
        "view_earnings", "manage_teacher_payouts",
        "process_teacher_payouts",
        "view_tax_data", "manage_tax_settings",
        "manage_pricing_plans",
        "view_notifications", "manage_own_notification_settings",
        "reconcile_payments",
        "view_balance_sheet",
    }

    allowed_actions = {
        "view:profile", "edit:profile",
        "list:all_payments", "view:any_payment",
        "list:all_transactions", "view:any_transaction",
        "list:all_invoices", "view:any_invoice", "manage:invoice",
        "create:refund", "issue:refund",
        "confirm:payment", "mark:payment_failed",
        "list:all_subscriptions", "view:any_subscription", "manage:subscription",
        "create:coupon", "manage:coupon", "deactivate:coupon",
        "view:payment_analytics",
        "generate:financial_report",
        "export:financial_data",
        "manage:payment_gateways",
        "view:earnings", "view:teacher_earnings",
        "process:teacher_payout",
        "view:tax_data", "manage:tax_settings",
        "manage:pricing_plans",
        "view:notifications", "edit:own_notification_settings",
        "reconcile:payments",
        "view:balance_sheet",
        "mark:invoice_paid", "mark:invoice_void",
        "send:invoice_reminder",
        "download:financial_reports",
        "view:payout_history",
        "adjust:account_balance",
    }

    accessible_resources = {
        "own_profile",
        "all_payments", "all_transactions",
        "all_invoices", "invoice_management",
        "refund_processing",
        "all_subscriptions", "subscription_management",
        "coupons", "coupon_management",
        "payment_analytics",
        "financial_reports",
        "financial_data_exports",
        "payment_gateway_configs",
        "earnings_data", "teacher_payouts",
        "tax_data", "tax_settings",
        "pricing_plans",
        "own_notifications",
        "reconciliation_tools",
        "balance_sheet",
        "payout_history",
        "user_account_balances",
    }

    def get_dashboard_data(self, db: Session) -> dict[str, Any]:
        from services.payment_service import payment_service
        from services.analytics_service import analytics_service
        payment_summary = payment_service.get_payment_summary(db, days=30)
        dashboard = analytics_service.get_platform_dashboard(db)
        return {
            "role": self.role,
            "role_name": self.role_name,
            "user_id": self._user_id,
            "payment_summary_30d": payment_summary,
            "total_revenue_30d": payment_summary.get("net_amount", 0.0),
            "total_payments_30d": payment_summary.get("total_payments", 0),
            "success_rate_percent": payment_summary.get("success_rate_percent", 0.0),
            "pending_refunds": 0,
            "pending_payouts": 0,
            "active_coupons": 0,
            "platform_overview": dashboard,
            "recommendations": [
                "Process pending refunds and payouts",
                "Review failed payments for patterns",
                "Analyze coupon usage for ROI",
                "Generate monthly financial report",
            ],
        }

    def can_manage_payments(self) -> bool:
        return True

    def can_issue_refunds(self) -> bool:
        return True
