from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Text, JSON, ForeignKey, Index,
)
from sqlalchemy.orm import relationship

from database.connection import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    type = Column(String(100), nullable=False, index=True)
    category = Column(String(100), nullable=True, index=True)
    priority = Column(String(20), nullable=False, default="normal", index=True)
    title = Column(String(500), nullable=False)
    message = Column(Text, nullable=True)
    rich_body_html = Column(Text, nullable=True)
    summary = Column(String(500), nullable=True)
    image_url = Column(String(1000), nullable=True)
    icon = Column(String(100), nullable=True)
    action_label = Column(String(200), nullable=True)
    action_url = Column(String(1000), nullable=True)
    action_type = Column(String(50), nullable=True)
    related_type = Column(String(100), nullable=True)
    related_id = Column(Integer, nullable=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="SET NULL"), nullable=True)
    enrollment_id = Column(Integer, ForeignKey("enrollments.id", ondelete="SET NULL"), nullable=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id", ondelete="SET NULL"), nullable=True)
    payment_id = Column(Integer, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True)
    sender_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    sender_name = Column(String(300), nullable=True)
    data = Column(JSON, nullable=True, default=dict)
    channels = Column(JSON, nullable=True, default=list)
    channel_results = Column(JSON, nullable=True, default=dict)
    is_read = Column(Boolean, nullable=False, default=False, index=True)
    read_at = Column(DateTime(timezone=True), nullable=True)
    is_seen = Column(Boolean, nullable=False, default=False, index=True)
    seen_at = Column(DateTime(timezone=True), nullable=True)
    is_archived = Column(Boolean, nullable=False, default=False, index=True)
    archived_at = Column(DateTime(timezone=True), nullable=True)
    is_pinned = Column(Boolean, nullable=False, default=False)
    scheduled_at = Column(DateTime(timezone=True), nullable=True)
    sent_at = Column(DateTime(timezone=True), nullable=True, index=True)
    delivered_at = Column(DateTime(timezone=True), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=True, index=True)
    template_id = Column(String(255), nullable=True)
    locale = Column(String(10), nullable=True, default="en")
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    user = relationship("User", foreign_keys=[user_id])


class NotificationPreference(Base):
    __tablename__ = "notification_preferences"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    email_enabled = Column(Boolean, nullable=False, default=True)
    sms_enabled = Column(Boolean, nullable=False, default=True)
    push_enabled = Column(Boolean, nullable=False, default=True)
    in_app_enabled = Column(Boolean, nullable=False, default=True)
    marketing_enabled = Column(Boolean, nullable=False, default=False)
    promotional_enabled = Column(Boolean, nullable=False, default=False)
    product_updates_enabled = Column(Boolean, nullable=False, default=True)
    announcements_enabled = Column(Boolean, nullable=False, default=True)
    security_alerts_enabled = Column(Boolean, nullable=False, default=True)
    course_updates_enabled = Column(Boolean, nullable=False, default=True)
    grade_releases_enabled = Column(Boolean, nullable=False, default=True)
    assignment_due_reminders_enabled = Column(Boolean, nullable=False, default=True)
    enrollment_confirmation_enabled = Column(Boolean, nullable=False, default=True)
    payment_receipts_enabled = Column(Boolean, nullable=False, default=True)
    subscription_renewal_reminders_enabled = Column(Boolean, nullable=False, default=True)
    discussion_mentions_enabled = Column(Boolean, nullable=False, default=True)
    discussion_replies_enabled = Column(Boolean, nullable=False, default=True)
    friend_requests_enabled = Column(Boolean, nullable=False, default=True)
    achievement_unlocks_enabled = Column(Boolean, nullable=False, default=True)
    leaderboard_updates_enabled = Column(Boolean, nullable=False, default=False)
    daily_digest_enabled = Column(Boolean, nullable=False, default=False)
    weekly_digest_enabled = Column(Boolean, nullable=False, default=True)
    monthly_digest_enabled = Column(Boolean, nullable=False, default=False)
    quiet_hours_start = Column(String(10), nullable=True)
    quiet_hours_end = Column(String(10), nullable=True)
    quiet_hours_timezone = Column(String(50), nullable=True, default="Africa/Addis_Ababa")
    preferred_language = Column(String(10), nullable=True, default="en")
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)

    user = relationship("User", foreign_keys=[user_id])


class NotificationTemplate(Base):
    __tablename__ = "notification_templates"

    id = Column(Integer, primary_key=True, autoincrement=True)
    template_id = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(300), nullable=False)
    description = Column(String(1000), nullable=True)
    type = Column(String(100), nullable=False, index=True)
    category = Column(String(100), nullable=True)
    locale = Column(String(10), nullable=False, default="en", index=True)
    channel = Column(String(50), nullable=False)
    subject_template = Column(String(1000), nullable=True)
    title_template = Column(String(1000), nullable=True)
    body_template = Column(Text, nullable=True)
    body_html_template = Column(Text, nullable=True)
    sms_template = Column(String(1600), nullable=True)
    push_title_template = Column(String(1000), nullable=True)
    push_body_template = Column(String(1000), nullable=True)
    variables_schema = Column(JSON, nullable=True, default=dict)
    sample_variables = Column(JSON, nullable=True, default=dict)
    layout = Column(String(100), nullable=True)
    include_branding = Column(Boolean, nullable=False, default=True)
    include_unsubscribe_link = Column(Boolean, nullable=False, default=True)
    preheader_text = Column(String(300), nullable=True)
    cta_label = Column(String(200), nullable=True)
    cta_url_template = Column(String(1000), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, index=True)
    version = Column(Integer, nullable=False, default=1)
    additional_metadata = Column(JSON, nullable=True, default=dict)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)


__all__ = ["Notification", "NotificationPreference", "NotificationTemplate"]
