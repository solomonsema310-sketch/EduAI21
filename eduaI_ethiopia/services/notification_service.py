from __future__ import annotations
from typing import Optional, Any
from datetime import datetime, timezone, timedelta
from sqlalchemy.orm import Session

from database.repositories import BaseRepository
from models.notification import Notification, NotificationPreference, NotificationTemplate
from models.user import User


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class NotificationService:
    def __init__(self):
        self.notification_repo = BaseRepository(Notification)
        self.preference_repo = BaseRepository(NotificationPreference)
        self.template_repo = BaseRepository(NotificationTemplate)
        self.user_repo = BaseRepository(User)

    def send_notification(
        self,
        db: Session,
        user_id: int,
        title: str,
        message: str,
        notification_type: str = "info",
        category: str = "general",
        priority: str = "normal",
        rich_body: Optional[str] = None,
        summary: Optional[str] = None,
        image_url: Optional[str] = None,
        icon: Optional[str] = None,
        action_label: Optional[str] = None,
        action_url: Optional[str] = None,
        action_type: Optional[str] = None,
        related_type: Optional[str] = None,
        related_id: Optional[int] = None,
        course_id: Optional[int] = None,
        enrollment_id: Optional[int] = None,
        quiz_id: Optional[int] = None,
        payment_id: Optional[int] = None,
        sender_type: Optional[str] = None,
        sender_id: Optional[int] = None,
        sender_name: Optional[str] = None,
        data: Optional[dict] = None,
        channels: Optional[list] = None,
        template_id: Optional[str] = None,
        locale: Optional[str] = None,
        scheduled_at: Optional[datetime] = None,
        expires_at: Optional[datetime] = None,
        additional_metadata: Optional[dict] = None,
    ) -> Notification:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        pref = self.get_or_create_preferences(db, user_id)
        effective_channels = list(channels or ["in_app"])
        if pref:
            in_app_enabled = getattr(pref, "in_app_enabled", True)
            email_enabled = getattr(pref, "email_enabled", True)
            sms_enabled = getattr(pref, "sms_enabled", False)
            push_enabled = getattr(pref, "push_enabled", True)
            filtered = []
            for ch in effective_channels:
                if ch == "in_app" and in_app_enabled:
                    filtered.append(ch)
                elif ch == "email" and email_enabled:
                    filtered.append(ch)
                elif ch == "sms" and sms_enabled:
                    filtered.append(ch)
                elif ch == "push" and push_enabled:
                    filtered.append(ch)
            if filtered:
                effective_channels = filtered
        now = _utcnow()
        channel_results: dict[str, Any] = {}
        for ch in effective_channels:
            channel_results[ch] = {
                "status": "sent" if scheduled_at is None or scheduled_at <= now else "scheduled",
                "sent_at": now.isoformat() if scheduled_at is None or scheduled_at <= now else None,
            }
        notification = Notification(
            user_id=user_id,
            type=notification_type,
            category=category,
            priority=priority,
            title=title,
            message=message,
            rich_body=rich_body,
            summary=summary or message[:100] if message else None,
            image_url=image_url,
            icon=icon,
            action_label=action_label,
            action_url=action_url,
            action_type=action_type,
            related_type=related_type,
            related_id=related_id,
            course_id=course_id,
            enrollment_id=enrollment_id,
            quiz_id=quiz_id,
            payment_id=payment_id,
            sender_type=sender_type,
            sender_id=sender_id,
            sender_name=sender_name,
            data=data or {},
            channels=effective_channels,
            channel_results=channel_results,
            is_read=False,
            is_seen=False,
            is_archived=False,
            is_pinned=False,
            scheduled_at=scheduled_at,
            sent_at=now if scheduled_at is None or scheduled_at <= now else None,
            delivered_at=now if scheduled_at is None or scheduled_at <= now else None,
            expires_at=expires_at,
            template_id=template_id,
            locale=locale,
            additional_metadata=additional_metadata or {},
            created_at=now,
        )
        db.add(notification)
        db.commit()
        db.refresh(notification)
        return notification

    def get_user_notifications(
        self,
        db: Session,
        user_id: int,
        page: int = 1,
        page_size: int = 50,
        category: Optional[str] = None,
        only_unread: bool = False,
        include_archived: bool = False,
    ) -> dict:
        filters: dict[str, Any] = {"user_id": user_id}
        if category:
            filters["category"] = category
        all_items = self.notification_repo.get_all(db)
        items = [n for n in all_items if getattr(n, "user_id", None) == user_id]
        if category:
            items = [n for n in items if getattr(n, "category", "") == category]
        if only_unread:
            items = [n for n in items if not getattr(n, "is_read", False)]
        if not include_archived:
            items = [n for n in items if not getattr(n, "is_archived", False)]
        items.sort(key=lambda n: getattr(n, "created_at", n) or _utcnow(), reverse=True)
        total = len(items)
        start = (page - 1) * page_size
        end = start + page_size
        paged = items[start:end]
        total_pages = (total + page_size - 1) // page_size if page_size > 0 else 1
        return {
            "items": paged,
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
            "unread_count": sum(1 for n in items if not getattr(n, "is_read", False)),
        }

    def mark_as_read(
        self, db: Session, notification_id: int, user_id: Optional[int] = None,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        if user_id is not None and int(getattr(notification, "user_id", 0) or 0) != int(user_id):
            return None
        return self.notification_repo.update(db, notification, {
            "is_read": True,
            "read_at": _utcnow(),
        })

    def mark_all_as_read(self, db: Session, user_id: int) -> int:
        all_items = self.notification_repo.get_all_by_field(db, "user_id", user_id)
        count = 0
        for n in all_items:
            if not getattr(n, "is_read", False):
                n.is_read = True
                n.read_at = _utcnow()
                db.add(n)
                count += 1
        db.commit()
        return count

    def mark_as_seen(
        self, db: Session, notification_id: int,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        return self.notification_repo.update(db, notification, {
            "is_seen": True,
            "seen_at": _utcnow(),
        })

    def archive_notification(
        self, db: Session, notification_id: int, user_id: Optional[int] = None,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        if user_id is not None and int(getattr(notification, "user_id", 0) or 0) != int(user_id):
            return None
        return self.notification_repo.update(db, notification, {
            "is_archived": True,
            "archived_at": _utcnow(),
        })

    def unarchive_notification(
        self, db: Session, notification_id: int,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        return self.notification_repo.update(db, notification, {
            "is_archived": False,
            "archived_at": None,
        })

    def pin_notification(
        self, db: Session, notification_id: int,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        return self.notification_repo.update(db, notification, {"is_pinned": True})

    def unpin_notification(
        self, db: Session, notification_id: int,
    ) -> Optional[Notification]:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return None
        return self.notification_repo.update(db, notification, {"is_pinned": False})

    def delete_notification(
        self, db: Session, notification_id: int, user_id: Optional[int] = None,
    ) -> bool:
        notification = self.notification_repo.get_by_id(db, notification_id)
        if not notification:
            return False
        if user_id is not None and int(getattr(notification, "user_id", 0) or 0) != int(user_id):
            return False
        db.delete(notification)
        db.commit()
        return True

    def get_or_create_preferences(
        self, db: Session, user_id: int,
    ) -> NotificationPreference:
        existing = self.preference_repo.get_by_field(db, "user_id", user_id)
        if existing:
            return existing
        prefs = NotificationPreference(
            user_id=user_id,
            email_enabled=True,
            sms_enabled=False,
            push_enabled=True,
            in_app_enabled=True,
            marketing_email_enabled=False,
            marketing_sms_enabled=False,
            marketing_push_enabled=False,
            promotional_email_enabled=False,
            promotional_sms_enabled=False,
            promotional_push_enabled=False,
            course_update_email_enabled=True,
            course_update_sms_enabled=False,
            course_update_push_enabled=True,
            course_update_in_app_enabled=True,
            assignment_email_enabled=True,
            assignment_sms_enabled=False,
            assignment_push_enabled=True,
            assignment_in_app_enabled=True,
            quiz_email_enabled=True,
            quiz_sms_enabled=False,
            quiz_push_enabled=True,
            quiz_in_app_enabled=True,
            grade_email_enabled=True,
            grade_sms_enabled=False,
            grade_push_enabled=True,
            grade_in_app_enabled=True,
            payment_email_enabled=True,
            payment_sms_enabled=True,
            payment_push_enabled=True,
            payment_in_app_enabled=True,
            security_email_enabled=True,
            security_sms_enabled=True,
            security_push_enabled=True,
            security_in_app_enabled=True,
            support_email_enabled=True,
            support_sms_enabled=False,
            support_push_enabled=True,
            support_in_app_enabled=True,
            parent_email_enabled=True,
            parent_sms_enabled=False,
            parent_push_enabled=True,
            parent_in_app_enabled=True,
            community_email_enabled=False,
            community_push_enabled=True,
            community_in_app_enabled=True,
            quiet_hours_start=None,
            quiet_hours_end=None,
            timezone="Africa/Addis_Ababa",
            preferred_language="en",
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(prefs)
        db.commit()
        db.refresh(prefs)
        return prefs

    def update_preferences(
        self,
        db: Session,
        user_id: int,
        update_data: dict[str, Any],
    ) -> Optional[NotificationPreference]:
        prefs = self.get_or_create_preferences(db, user_id)
        safe = {}
        for k, v in update_data.items():
            if k in {"id", "user_id", "created_at"}:
                continue
            safe[k] = v
        safe["updated_at"] = _utcnow()
        return self.preference_repo.update(db, prefs, safe)

    def create_template(
        self,
        db: Session,
        template_id: str,
        name: str,
        notification_type: str,
        body_template: str,
        category: str = "general",
        locale: str = "en",
        channel: str = "in_app",
        description: Optional[str] = None,
        subject_template: Optional[str] = None,
        title_template: Optional[str] = None,
        html_body_template: Optional[str] = None,
        sms_body_template: Optional[str] = None,
        push_title_template: Optional[str] = None,
        push_body_template: Optional[str] = None,
        variables_schema: Optional[dict] = None,
        sample_variables: Optional[dict] = None,
        layout: Optional[str] = None,
        is_active: bool = True,
        version: str = "1.0",
    ) -> NotificationTemplate:
        existing = self.template_repo.get_by_field(db, "template_id", template_id)
        if existing:
            raise ValueError(f"Template {template_id} already exists")
        template = NotificationTemplate(
            template_id=template_id,
            name=name,
            description=description,
            type=notification_type,
            category=category,
            locale=locale,
            channel=channel,
            subject_template=subject_template,
            title_template=title_template or name,
            body_template=body_template,
            html_body_template=html_body_template,
            sms_body_template=sms_body_template,
            push_title_template=push_title_template,
            push_body_template=push_body_template,
            variables_schema=variables_schema or {},
            sample_variables=sample_variables or {},
            layout=layout,
            is_active=is_active,
            version=version,
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(template)
        db.commit()
        db.refresh(template)
        return template

    def send_bulk_notification(
        self,
        db: Session,
        user_ids: list[int],
        title: str,
        message: str,
        **kwargs: Any,
    ) -> list[Notification]:
        results = []
        for uid in user_ids:
            try:
                n = self.send_notification(db, user_id=uid, title=title, message=message, **kwargs)
                results.append(n)
            except Exception:
                pass
        return results

    def send_course_enrollment_notification(
        self, db: Session, user_id: int, course_title: str, course_id: int,
    ) -> Optional[Notification]:
        title = f"Enrolled in {course_title}"
        message = f"You have been successfully enrolled in the course '{course_title}'. Happy learning!"
        try:
            return self.send_notification(
                db,
                user_id=user_id,
                title=title,
                message=message,
                notification_type="success",
                category="course",
                priority="normal",
                related_type="course",
                related_id=course_id,
                course_id=course_id,
                channels=["in_app", "email", "push"],
            )
        except Exception:
            return None

    def send_quiz_graded_notification(
        self,
        db: Session,
        user_id: int,
        quiz_title: str,
        score_percent: float,
        is_passed: bool,
        quiz_id: Optional[int] = None,
    ) -> Optional[Notification]:
        status = "Passed" if is_passed else "Not Passed"
        title = f"Quiz {status}: {quiz_title}"
        message = f"Your quiz '{quiz_title}' has been graded. Score: {score_percent:.1f}%. Status: {status}."
        try:
            return self.send_notification(
                db,
                user_id=user_id,
                title=title,
                message=message,
                notification_type="grade" if is_passed else "warning",
                category="quiz",
                priority="high",
                related_type="quiz",
                related_id=quiz_id,
                quiz_id=quiz_id,
                data={"score_percent": score_percent, "is_passed": is_passed},
                channels=["in_app", "email", "push"],
            )
        except Exception:
            return None

    def send_payment_confirmation_notification(
        self,
        db: Session,
        user_id: int,
        amount: float,
        currency: str,
        transaction_id: str,
        payment_id: Optional[int] = None,
    ) -> Optional[Notification]:
        from utils.helpers import format_currency
        formatted = format_currency(amount, currency)
        title = "Payment Confirmed"
        message = f"Your payment of {formatted} has been confirmed. Transaction ID: {transaction_id}. Thank you!"
        try:
            return self.send_notification(
                db,
                user_id=user_id,
                title=title,
                message=message,
                notification_type="success",
                category="payment",
                priority="high",
                related_type="payment",
                related_id=payment_id,
                payment_id=payment_id,
                data={"amount": amount, "currency": currency, "transaction_id": transaction_id},
                channels=["in_app", "email", "sms", "push"],
            )
        except Exception:
            return None

    def send_security_notification(
        self,
        db: Session,
        user_id: int,
        security_event: str,
        details: Optional[dict] = None,
    ) -> Optional[Notification]:
        title = f"Security Alert: {security_event.replace('_', ' ').title()}"
        message_parts = {
            "password_changed": "Your account password was recently changed.",
            "login_new_device": "A new login was detected on your account.",
            "email_changed": "Your account email was recently changed.",
            "account_locked": "Your account has been temporarily locked due to multiple failed login attempts.",
            "verification_needed": "Please verify your email address to unlock full account features.",
        }
        message = message_parts.get(security_event, f"Security event: {security_event}")
        try:
            return self.send_notification(
                db,
                user_id=user_id,
                title=title,
                message=message,
                notification_type="security",
                category="security",
                priority="urgent",
                sender_type="system",
                sender_name="EduAI Security",
                data=details or {},
                channels=["in_app", "email", "sms", "push"],
            )
        except Exception:
            return None

    def get_notification(self, db: Session, notification_id: int) -> Optional[Notification]:
        return self.notification_repo.get_by_id(db, notification_id)

    def get_unread_count(self, db: Session, user_id: int) -> int:
        all_items = self.notification_repo.get_all_by_field(db, "user_id", user_id)
        return sum(1 for n in all_items if not getattr(n, "is_read", False) and not getattr(n, "is_archived", False))


notification_service = NotificationService()
