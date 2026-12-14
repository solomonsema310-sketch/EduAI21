from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Text, Float, JSON, ForeignKey, Index, BigInteger,
)
from sqlalchemy.orm import relationship

from database.connection import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    transaction_id = Column(String(255), unique=True, nullable=False, index=True)
    external_reference = Column(String(255), nullable=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    payer_name = Column(String(300), nullable=True)
    payer_email = Column(String(255), nullable=True)
    payer_phone = Column(String(50), nullable=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False, default="ETB")
    amount_etb = Column(Float, nullable=True)
    exchange_rate = Column(Float, nullable=True)
    purpose = Column(String(100), nullable=True, index=True)
    description = Column(String(1000), nullable=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="SET NULL"), nullable=True)
    enrollment_id = Column(Integer, ForeignKey("enrollments.id", ondelete="SET NULL"), nullable=True)
    subscription_id = Column(Integer, ForeignKey("subscriptions.id", ondelete="SET NULL"), nullable=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id", ondelete="SET NULL"), nullable=True)
    payment_method = Column(String(100), nullable=True, index=True)
    payment_provider = Column(String(100), nullable=True, index=True)
    provider_transaction_id = Column(String(500), nullable=True)
    provider_response_raw = Column(JSON, nullable=True)
    status = Column(String(50), nullable=False, default="pending", index=True)
    status_message = Column(String(500), nullable=True)
    initiated_at = Column(DateTime(timezone=True), nullable=True)
    confirmed_at = Column(DateTime(timezone=True), nullable=True)
    failed_at = Column(DateTime(timezone=True), nullable=True)
    failure_reason = Column(String(1000), nullable=True)
    refunded_at = Column(DateTime(timezone=True), nullable=True)
    refunded_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    refund_reason = Column(String(1000), nullable=True)
    coupon_id = Column(Integer, nullable=True)
    coupon_code = Column(String(100), nullable=True)
    coupon_discount_amount = Column(Float, nullable=True)
    raw_metadata = Column("metadata", JSON, nullable=True, default=dict)
    callback_url = Column(String(1000), nullable=True)
    success_redirect_url = Column(String(1000), nullable=True)
    failure_redirect_url = Column(String(1000), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    transaction_id = Column(String(255), unique=True, nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    payment_id = Column(Integer, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id", ondelete="SET NULL"), nullable=True)
    type = Column(String(50), nullable=False, index=True)
    direction = Column(String(20), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False, default="ETB")
    running_balance = Column(Float, nullable=True)
    reference = Column(String(500), nullable=True)
    description = Column(String(1000), nullable=True)
    status = Column(String(50), nullable=False, default="completed", index=True)
    performed_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    occurred_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    raw_metadata = Column("metadata", JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_number = Column(String(100), unique=True, nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="SET NULL"), nullable=True)
    subscription_id = Column(Integer, ForeignKey("subscriptions.id", ondelete="SET NULL"), nullable=True)
    billing_name = Column(String(300), nullable=True)
    billing_email = Column(String(255), nullable=True)
    billing_phone = Column(String(50), nullable=True)
    billing_address = Column(String(1000), nullable=True)
    billing_city = Column(String(100), nullable=True)
    billing_region = Column(String(100), nullable=True)
    billing_country = Column(String(100), nullable=True)
    tax_id = Column(String(100), nullable=True)
    subtotal = Column(Float, nullable=False, default=0.0)
    tax_amount = Column(Float, nullable=False, default=0.0)
    tax_percent = Column(Float, nullable=True)
    discount_amount = Column(Float, nullable=False, default=0.0)
    coupon_id = Column(Integer, nullable=True)
    coupon_code = Column(String(100), nullable=True)
    total_amount = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False, default="ETB")
    status = Column(String(50), nullable=False, default="draft", index=True)
    due_date = Column(DateTime(timezone=True), nullable=True)
    paid_at = Column(DateTime(timezone=True), nullable=True)
    payment_id = Column(Integer, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True)
    notes = Column(Text, nullable=True)
    terms_and_conditions = Column(Text, nullable=True)
    line_items = Column(JSON, nullable=True, default=list)
    raw_metadata = Column("metadata", JSON, nullable=True, default=dict)
    issued_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    plan_code = Column(String(100), nullable=False, index=True)
    plan_name = Column(String(300), nullable=True)
    description = Column(String(1000), nullable=True)
    tier = Column(String(50), nullable=True)
    features = Column(JSON, nullable=True, default=list)
    billing_cycle = Column(String(50), nullable=False, default="monthly")
    amount = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False, default="ETB")
    status = Column(String(50), nullable=False, default="active", index=True)
    started_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    trial_started_at = Column(DateTime(timezone=True), nullable=True)
    trial_ended_at = Column(DateTime(timezone=True), nullable=True)
    current_period_start = Column(DateTime(timezone=True), nullable=True)
    current_period_end = Column(DateTime(timezone=True), nullable=True)
    ends_at = Column(DateTime(timezone=True), nullable=True)
    cancelled_at = Column(DateTime(timezone=True), nullable=True)
    cancel_reason = Column(String(1000), nullable=True)
    paused_at = Column(DateTime(timezone=True), nullable=True)
    auto_renew = Column(Boolean, nullable=False, default=True)
    payment_method_id = Column(String(255), nullable=True)
    last_payment_id = Column(Integer, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True)
    raw_metadata = Column("metadata", JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(300), nullable=True)
    description = Column(String(1000), nullable=True)
    discount_type = Column(String(20), nullable=False, default="percent")
    discount_value = Column(Float, nullable=False)
    min_purchase_amount = Column(Float, nullable=True)
    max_discount_amount = Column(Float, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, index=True)
    usage_limit = Column(Integer, nullable=True)
    usage_count = Column(Integer, nullable=False, default=0)
    per_user_limit = Column(Integer, nullable=True)
    applicable_course_ids = Column(JSON, nullable=True, default=list)
    applicable_plan_codes = Column(JSON, nullable=True, default=list)
    applicable_user_ids = Column(JSON, nullable=True, default=list)
    exclude_course_ids = Column(JSON, nullable=True, default=list)
    valid_from = Column(DateTime(timezone=True), nullable=True)
    valid_until = Column(DateTime(timezone=True), nullable=True)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    raw_metadata = Column("metadata", JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)


__all__ = ["Payment", "Transaction", "Invoice", "Subscription", "Coupon"]
