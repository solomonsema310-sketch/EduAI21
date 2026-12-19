from __future__ import annotations
from typing import Optional, Any
from datetime import datetime, timezone, timedelta
from sqlalchemy.orm import Session

from database.repositories import BaseRepository
from models.payment import Payment, Transaction, Invoice, Subscription, Coupon
from models.user import User
from models.course import Course, Enrollment
from utils.helpers import generate_transaction_id
from utils.validators import (
    validate_email, validate_currency, validate_amount,
    validate_positive_int, validate_string_length,
)
from utils.constants import (
    SUPPORTED_CURRENCIES, PAYMENT_METHODS, PAYMENT_STATUSES,
    STATUS_PENDING, STATUS_COMPLETED, STATUS_ACTIVE,
    STATUS_PAID, STATUS_FAILED, STATUS_REFUNDED,
)


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class PaymentService:
    def __init__(self):
        self.payment_repo = BaseRepository(Payment)
        self.transaction_repo = BaseRepository(Transaction)
        self.invoice_repo = BaseRepository(Invoice)
        self.subscription_repo = BaseRepository(Subscription)
        self.coupon_repo = BaseRepository(Coupon)
        self.user_repo = BaseRepository(User)
        self.course_repo = BaseRepository(Course)
        self.enrollment_repo = BaseRepository(Enrollment)

    def create_payment(
        self,
        db: Session,
        user_id: int,
        amount: float,
        purpose: str,
        currency: str = "ETB",
        payment_method: str = "telebirr",
        course_id: Optional[int] = None,
        enrollment_id: Optional[int] = None,
        subscription_id: Optional[int] = None,
        invoice_id: Optional[int] = None,
        description: Optional[str] = None,
        payer_name: Optional[str] = None,
        payer_email: Optional[str] = None,
        payer_phone: Optional[str] = None,
        coupon_code: Optional[str] = None,
        callback_url: Optional[str] = None,
        success_url: Optional[str] = None,
        failure_url: Optional[str] = None,
    ) -> Payment:
        validate_amount(amount)
        currency = validate_currency(currency)
        transaction_id = generate_transaction_id("PAY")
        discount = 0.0
        if coupon_code:
            coupon = self.validate_coupon(db, coupon_code, amount=amount, user_id=user_id)
            if coupon["is_valid"]:
                discount = float(coupon.get("discount_amount", 0.0) or 0.0)
        final_amount = max(0.0, float(amount) - discount)
        payment = Payment(
            transaction_id=transaction_id,
            external_ref=None,
            user_id=user_id,
            payer_name=payer_name,
            payer_email=payer_email,
            payer_phone=payer_phone,
            amount=float(final_amount),
            currency=currency,
            purpose=purpose,
            description=description,
            course_id=course_id,
            enrollment_id=enrollment_id,
            subscription_id=subscription_id,
            invoice_id=invoice_id,
            payment_method=payment_method,
            payment_provider="chapa",
            status=STATUS_PENDING,
            status_message="Payment initiated",
            initiated_at=_utcnow(),
            coupon_code=coupon_code,
            coupon_discount_applied=discount,
            original_amount=float(amount),
            callback_url=callback_url,
            success_url=success_url,
            failure_url=failure_url,
        )
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    def confirm_payment(
        self,
        db: Session,
        transaction_id: str,
        provider_transaction_id: Optional[str] = None,
        provider_response: Optional[dict] = None,
    ) -> Optional[Payment]:
        payment = self.payment_repo.get_by_field(db, "transaction_id", transaction_id)
        if not payment:
            return None
        now = _utcnow()
        payment.status = STATUS_COMPLETED
        payment.status_message = "Payment completed successfully"
        payment.confirmed_at = now
        payment.provider_transaction_id = provider_transaction_id
        payment.provider_response = provider_response or {}
        db.add(payment)
        user_id = int(getattr(payment, "user_id", 0) or 0)
        amount = float(getattr(payment, "amount", 0.0) or 0.0)
        currency = getattr(payment, "currency", "ETB")
        self._record_transaction(
            db,
            user_id=user_id,
            payment_id=int(getattr(payment, "id", 0) or 0),
            transaction_type="payment",
            direction="incoming",
            amount=amount,
            currency=currency,
            reference=transaction_id,
            description=getattr(payment, "description", "Payment"),
        )
        course_id = getattr(payment, "course_id", None)
        enrollment_id = getattr(payment, "enrollment_id", None)
        if course_id and user_id and not enrollment_id:
            from services.course_service import course_service
            try:
                enrollment = course_service.enroll_student(
                    db,
                    user_id=user_id,
                    course_id=int(course_id),
                    payment_id=int(getattr(payment, "id", 0) or 0),
                    enrollment_method="paid",
                    coupon_code=getattr(payment, "coupon_code", None),
                )
                payment.enrollment_id = int(getattr(enrollment, "id", 0) or None)
                db.add(payment)
            except Exception:
                pass
        invoice_id = getattr(payment, "invoice_id", None)
        if invoice_id:
            invoice = self.invoice_repo.get_by_id(db, int(invoice_id))
            if invoice:
                invoice.status = STATUS_PAID
                invoice.paid_at = now
                invoice.payment_id = int(getattr(payment, "id", 0) or 0)
                db.add(invoice)
        subscription_id = getattr(payment, "subscription_id", None)
        if subscription_id:
            sub = self.subscription_repo.get_by_id(db, int(subscription_id))
            if sub:
                sub.status = STATUS_ACTIVE
                now_dt = _utcnow()
                if getattr(sub, "billing_cycle", "") == "monthly":
                    sub.current_period_end = now_dt + timedelta(days=30)
                elif getattr(sub, "billing_cycle", "") == "yearly":
                    sub.current_period_end = now_dt + timedelta(days=365)
                else:
                    sub.current_period_end = now_dt + timedelta(days=30)
                sub.last_payment_id = int(getattr(payment, "id", 0) or 0)
                db.add(sub)
        db.commit()
        db.refresh(payment)
        return payment

    def _record_transaction(
        self,
        db: Session,
        user_id: int,
        payment_id: Optional[int],
        transaction_type: str,
        direction: str,
        amount: float,
        currency: str,
        reference: Optional[str] = None,
        description: Optional[str] = None,
        invoice_id: Optional[int] = None,
        performed_by: Optional[int] = None,
    ) -> Transaction:
        transaction_id = generate_transaction_id("TXN")
        all_txns = self.transaction_repo.get_all_by_field(db, "user_id", user_id)
        balance = 0.0
        for t in all_txns:
            bal = getattr(t, "running_balance", 0.0)
            try:
                balance = float(bal)
            except (TypeError, ValueError):
                pass
        direction_factor = 1.0 if direction == "incoming" else -1.0
        new_balance = balance + direction_factor * float(amount)
        txn = Transaction(
            transaction_id=transaction_id,
            user_id=user_id,
            payment_id=payment_id,
            invoice_id=invoice_id,
            type=transaction_type,
            direction=direction,
            amount=float(amount),
            currency=currency,
            running_balance=round(new_balance, 2),
            reference=reference,
            description=description,
            status=STATUS_COMPLETED,
            performed_by=performed_by,
            occurred_at=_utcnow(),
        )
        db.add(txn)
        db.commit()
        db.refresh(txn)
        return txn

    def fail_payment(
        self,
        db: Session,
        transaction_id: str,
        error_message: str = "Payment failed",
        provider_response: Optional[dict] = None,
    ) -> Optional[Payment]:
        payment = self.payment_repo.get_by_field(db, "transaction_id", transaction_id)
        if not payment:
            return None
        payment.status = STATUS_FAILED
        payment.status_message = error_message
        payment.failed_at = _utcnow()
        payment.provider_response = provider_response or {}
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    def refund_payment(
        self,
        db: Session,
        transaction_id: str,
        reason: str = "Customer requested refund",
        refund_amount: Optional[float] = None,
    ) -> Optional[Payment]:
        payment = self.payment_repo.get_by_field(db, "transaction_id", transaction_id)
        if not payment:
            return None
        if getattr(payment, "status", "") != STATUS_COMPLETED:
            raise ValueError("Only completed payments can be refunded")
        original_amount = float(getattr(payment, "amount", 0.0) or 0.0)
        refund = float(refund_amount) if refund_amount is not None else original_amount
        if refund > original_amount:
            raise ValueError("Refund amount cannot exceed original payment amount")
        payment.status = STATUS_REFUNDED
        payment.status_message = f"Refunded: {reason}"
        payment.refunded_at = _utcnow()
        payment.refund_amount = refund
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    def get_payment(self, db: Session, payment_id: int) -> Optional[Payment]:
        return self.payment_repo.get_by_id(db, payment_id)

    def get_payment_by_transaction_id(
        self, db: Session, transaction_id: str,
    ) -> Optional[Payment]:
        return self.payment_repo.get_by_field(db, "transaction_id", transaction_id)

    def get_user_payments(
        self,
        db: Session,
        user_id: int,
        page: int = 1,
        page_size: int = 50,
        status: Optional[str] = None,
    ) -> dict:
        filters: dict[str, Any] = {"user_id": user_id}
        if status:
            filters["status"] = status
        return self.payment_repo.paginate(
            db, page, page_size, filters=filters,
            order_by="initiated_at", order="desc",
        )

    def get_payments_by_status(
        self,
        db: Session,
        status: str,
        page: int = 1,
        limit: int = 50,
        page_size: Optional[int] = None,
    ) -> dict:
        resolved_page_size = int(page_size if page_size is not None else limit)
        return self.payment_repo.paginate(
            db,
            page,
            resolved_page_size,
            filters={"status": status},
            order_by="initiated_at",
            order="desc",
        )

    def generate_invoice(
        self,
        db: Session,
        user_id: int,
        items: list[dict[str, Any]],
        currency: str = "ETB",
        course_id: Optional[int] = None,
        subscription_id: Optional[int] = None,
        billing_name: Optional[str] = None,
        billing_email: Optional[str] = None,
        billing_phone: Optional[str] = None,
        billing_address: Optional[str] = None,
        billing_city: Optional[str] = None,
        billing_region: Optional[str] = None,
        billing_country: Optional[str] = None,
        tax_percent: float = 0.0,
        discount_percent: float = 0.0,
        coupon_code: Optional[str] = None,
        notes: Optional[str] = None,
        terms: Optional[str] = None,
        due_days: int = 7,
    ) -> Invoice:
        currency = validate_currency(currency)
        subtotal = 0.0
        line_items = []
        for idx, item in enumerate(items):
            qty = int(item.get("quantity", 1) or 1)
            unit = float(item.get("unit_price", 0.0) or 0.0)
            item_total = round(qty * unit, 2)
            subtotal += item_total
            line_items.append({
                "line_number": idx + 1,
                "description": item.get("description", f"Item {idx + 1}"),
                "quantity": qty,
                "unit_price": round(unit, 2),
                "total": item_total,
                "currency": currency,
                "course_id": item.get("course_id"),
                "subscription_id": item.get("subscription_id"),
            })
        subtotal = round(subtotal, 2)
        discount = round(subtotal * (float(discount_percent or 0.0) / 100.0), 2)
        if coupon_code:
            coupon_check = self.validate_coupon(db, coupon_code, amount=subtotal, user_id=user_id)
            if coupon_check["is_valid"]:
                discount = max(discount, float(coupon_check.get("discount_amount", 0.0) or 0.0))
        after_discount = max(0.0, subtotal - discount)
        tax = round(after_discount * (float(tax_percent or 0.0) / 100.0), 2)
        total = round(after_discount + tax, 2)
        invoice_number = generate_transaction_id("INV").replace("INV_", "INV-")
        due_date = _utcnow() + timedelta(days=max(0, int(due_days or 0)))
        user = self.user_repo.get_by_id(db, user_id)
        if user and not billing_email:
            billing_email = getattr(user, "email", None)
        if user and not billing_name:
            billing_name = getattr(user, "full_name", None)
        invoice = Invoice(
            invoice_number=invoice_number,
            user_id=user_id,
            course_id=course_id,
            subscription_id=subscription_id,
            billing_name=billing_name,
            billing_email=billing_email,
            billing_phone=billing_phone,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_region=billing_region,
            billing_country=billing_country,
            subtotal=subtotal,
            tax_amount=tax,
            tax_percent=float(tax_percent or 0.0),
            discount_amount=discount,
            discount_percent=float(discount_percent or 0.0),
            coupon_code=coupon_code,
            total_amount=total,
            currency=currency,
            status=STATUS_PENDING,
            due_date=due_date,
            notes=notes,
            terms=terms,
            line_items=line_items,
            issued_at=_utcnow(),
        )
        db.add(invoice)
        db.commit()
        db.refresh(invoice)
        return invoice

    def create_subscription(
        self,
        db: Session,
        user_id: int,
        plan_code: str,
        plan_name: str,
        amount: float,
        billing_cycle: str = "monthly",
        currency: str = "ETB",
        description: Optional[str] = None,
        tier: Optional[str] = None,
        features: Optional[list] = None,
        auto_renew: bool = True,
        trial_days: int = 0,
    ) -> Subscription:
        validate_amount(amount)
        currency = validate_currency(currency)
        validate_positive_int(int(trial_days), "trial_days", allow_zero=True)
        now = _utcnow()
        trial_end = now + timedelta(days=int(trial_days)) if trial_days > 0 else None
        billing_cycles_map = {
            "weekly": 7,
            "biweekly": 14,
            "monthly": 30,
            "quarterly": 90,
            "semiannual": 180,
            "yearly": 365,
        }
        cycle_days = billing_cycles_map.get(billing_cycle, 30)
        sub = Subscription(
            user_id=user_id,
            plan_code=plan_code,
            plan_name=plan_name,
            description=description,
            tier=tier,
            features=features or [],
            billing_cycle=billing_cycle,
            amount=float(amount),
            currency=currency,
            status="trialing" if trial_days > 0 else STATUS_PENDING,
            started_at=now,
            trial_started_at=now if trial_days > 0 else None,
            trial_ends_at=trial_end,
            current_period_start=now,
            current_period_end=now + timedelta(days=cycle_days),
            auto_renew=auto_renew,
            created_at=_utcnow(),
            updated_at=_utcnow(),
        )
        db.add(sub)
        db.commit()
        db.refresh(sub)
        return sub

    def create_coupon(
        self,
        db: Session,
        code: str,
        discount_type: str,
        discount_value: float,
        name: Optional[str] = None,
        description: Optional[str] = None,
        min_purchase_amount: float = 0.0,
        max_discount_amount: Optional[float] = None,
        is_active: bool = True,
        usage_limit: Optional[int] = None,
        per_user_limit: Optional[int] = None,
        applicable_course_ids: Optional[list] = None,
        exclude_course_ids: Optional[list] = None,
        applicable_subscription_plan_codes: Optional[list] = None,
        valid_from: Optional[datetime] = None,
        valid_until: Optional[datetime] = None,
        created_by: Optional[int] = None,
    ) -> Coupon:
        validate_string_length(code, "code", min_length=2, max_length=50)
        if discount_type not in ("percent", "fixed"):
            raise ValueError("discount_type must be 'percent' or 'fixed'")
        validate_positive_int(int(discount_value * 100), "discount_value", allow_zero=False)
        if discount_type == "percent" and (discount_value < 0 or discount_value > 100):
            raise ValueError("percent discount must be between 0 and 100")
        existing = self.coupon_repo.get_by_field(db, "code", code.upper())
        if existing:
            raise ValueError(f"Coupon code {code} already exists")
        coupon = Coupon(
            code=code.upper(),
            name=name or f"Coupon {code}",
            description=description,
            discount_type=discount_type,
            discount_value=float(discount_value),
            min_purchase_amount=float(min_purchase_amount or 0.0),
            max_discount_amount=max_discount_amount,
            is_active=is_active,
            usage_limit=usage_limit,
            usage_count=0,
            per_user_limit=per_user_limit,
            applicable_course_ids=applicable_course_ids or [],
            exclude_course_ids=exclude_course_ids or [],
            applicable_subscription_plan_codes=applicable_subscription_plan_codes or [],
            valid_from=valid_from or _utcnow(),
            valid_until=valid_until,
            created_by=created_by,
            created_at=_utcnow(),
        )
        db.add(coupon)
        db.commit()
        db.refresh(coupon)
        return coupon

    def validate_coupon(
        self,
        db: Session,
        code: str,
        amount: float = 0.0,
        user_id: Optional[int] = None,
        course_id: Optional[int] = None,
        subscription_plan_code: Optional[str] = None,
    ) -> dict[str, Any]:
        if not code:
            return {"is_valid": False, "message": "Coupon code is required"}
        coupon = self.coupon_repo.get_by_field(db, "code", code.upper())
        if not coupon:
            return {"is_valid": False, "message": "Coupon code not found"}
        if not getattr(coupon, "is_active", False):
            return {"is_valid": False, "message": "Coupon is not active"}
        now = _utcnow()
        valid_from = getattr(coupon, "valid_from", None)
        if valid_from and valid_from > now:
            return {"is_valid": False, "message": "Coupon is not yet valid"}
        valid_until = getattr(coupon, "valid_until", None)
        if valid_until and valid_until < now:
            return {"is_valid": False, "message": "Coupon has expired"}
        usage_limit = getattr(coupon, "usage_limit", None)
        usage_count = int(getattr(coupon, "usage_count", 0) or 0)
        if usage_limit is not None and usage_count >= int(usage_limit):
            return {"is_valid": False, "message": "Coupon usage limit reached"}
        min_purchase = float(getattr(coupon, "min_purchase_amount", 0.0) or 0.0)
        if min_purchase > 0 and float(amount) < min_purchase:
            return {
                "is_valid": False,
                "message": f"Minimum purchase amount of {min_purchase} required",
            }
        applicable_courses = getattr(coupon, "applicable_course_ids", None) or []
        exclude_courses = getattr(coupon, "exclude_course_ids", None) or []
        if course_id is not None and applicable_courses and int(course_id) not in [int(x) for x in applicable_courses]:
            return {"is_valid": False, "message": "Coupon not applicable to this course"}
        if course_id is not None and exclude_courses and int(course_id) in [int(x) for x in exclude_courses]:
            return {"is_valid": False, "message": "Coupon excluded for this course"}
        applicable_plans = getattr(coupon, "applicable_subscription_plan_codes", None) or []
        if subscription_plan_code and applicable_plans and subscription_plan_code not in applicable_plans:
            return {"is_valid": False, "message": "Coupon not applicable to this subscription plan"}
        discount_type = getattr(coupon, "discount_type", "percent")
        discount_value = float(getattr(coupon, "discount_value", 0.0) or 0.0)
        max_discount = getattr(coupon, "max_discount_amount", None)
        if discount_type == "percent":
            discount_amount = round(float(amount) * (discount_value / 100.0), 2)
            if max_discount is not None:
                discount_amount = min(discount_amount, float(max_discount))
        else:
            discount_amount = min(discount_value, float(amount))
        return {
            "is_valid": True,
            "message": "Coupon is valid",
            "coupon_id": getattr(coupon, "id", None),
            "code": getattr(coupon, "code", code),
            "discount_type": discount_type,
            "discount_value": discount_value,
            "discount_amount": round(discount_amount, 2),
            "final_amount": round(float(amount) - discount_amount, 2),
            "name": getattr(coupon, "name", None),
            "description": getattr(coupon, "description", None),
        }

    def get_invoice(self, db: Session, invoice_id: int) -> Optional[Invoice]:
        return self.invoice_repo.get_by_id(db, invoice_id)

    def get_user_subscriptions(
        self, db: Session, user_id: int, only_active: bool = True,
    ) -> list:
        subs = self.subscription_repo.get_all_by_field(db, "user_id", user_id)
        if only_active:
            subs = [s for s in subs if getattr(s, "status", "") in (STATUS_ACTIVE, "trialing")]
        return subs

    def cancel_subscription(
        self, db: Session, subscription_id: int, reason: Optional[str] = None,
    ) -> Optional[Subscription]:
        sub = self.subscription_repo.get_by_id(db, subscription_id)
        if not sub:
            return None
        sub.auto_renew = False
        sub.cancelled_at = _utcnow()
        sub.cancellation_reason = reason
        sub.updated_at = _utcnow()
        if not sub.current_period_end or sub.current_period_end <= _utcnow():
            sub.status = "cancelled"
        db.add(sub)
        db.commit()
        db.refresh(sub)
        return sub

    def get_payment_summary(
        self, db: Session, user_id: Optional[int] = None, days: int = 30,
    ) -> dict[str, Any]:
        all_payments = self.payment_repo.get_all(db)
        if user_id is not None:
            all_payments = [p for p in all_payments if getattr(p, "user_id", None) == user_id]
        total_count = len(all_payments)
        completed = [p for p in all_payments if getattr(p, "status", "") == STATUS_COMPLETED]
        pending = [p for p in all_payments if getattr(p, "status", "") == STATUS_PENDING]
        failed = [p for p in all_payments if getattr(p, "status", "") == STATUS_FAILED]
        refunded = [p for p in all_payments if getattr(p, "status", "") == STATUS_REFUNDED]
        total_amount = sum(float(getattr(p, "amount", 0.0) or 0.0) for p in completed)
        refund_amount = sum(float(getattr(p, "refund_amount", 0.0) or 0.0) for p in refunded)
        net_amount = total_amount - refund_amount
        return {
            "period_days": days,
            "user_id": user_id,
            "total_payments": total_count,
            "completed_count": len(completed),
            "pending_count": len(pending),
            "failed_count": len(failed),
            "refunded_count": len(refunded),
            "total_amount_collected": round(total_amount, 2),
            "total_amount_refunded": round(refund_amount, 2),
            "net_amount": round(net_amount, 2),
            "average_payment_amount": round(total_amount / len(completed), 2) if completed else 0.0,
            "success_rate_percent": round((len(completed) / total_count) * 100.0, 2) if total_count > 0 else 0.0,
            "generated_at": _utcnow().isoformat(),
        }


payment_service = PaymentService()
