from datetime import datetime, timezone
from typing import Optional, Any
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Text, Float, Date, JSON, BigInteger,
    ForeignKey, Index, UniqueConstraint,
)
from sqlalchemy.orm import backref, relationship, declarative_base

from database.connection import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=True, index=True)
    password_hash = Column(String(255), nullable=False)

    full_name = Column(String(200), nullable=True)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)

    phone = Column(String(50), nullable=True)
    address = Column(String(500), nullable=True)
    city = Column(String(100), nullable=True)
    region = Column(String(100), nullable=True)
    country = Column(String(100), nullable=True, default="Ethiopia")

    role = Column(String(50), nullable=False, default="student", index=True)
    profile_picture_url = Column(String(1000), nullable=True)
    bio = Column(Text, nullable=True)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(String(20), nullable=True)
    grade_level = Column(String(100), nullable=True)
    school = Column(String(200), nullable=True)
    language = Column(String(10), nullable=True, default="en")
    timezone = Column(String(50), nullable=True, default="Africa/Addis_Ababa")

    student_id = Column(String(100), nullable=True)
    teacher_id = Column(String(100), nullable=True)
    parent_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    specialization = Column(String(200), nullable=True)
    years_of_experience = Column(Integer, nullable=True)

    preferences = Column(JSON, nullable=True, default=dict)
    additional_metadata = Column(JSON, nullable=True, default=dict)

    is_active = Column(Boolean, nullable=False, default=True, index=True)
    is_verified = Column(Boolean, nullable=False, default=False, index=True)
    is_suspended = Column(Boolean, nullable=False, default=False, index=True)
    suspension_reason = Column(String(500), nullable=True)
    suspended_at = Column(DateTime(timezone=True), nullable=True)
    suspended_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    locked_until = Column(DateTime(timezone=True), nullable=True)
    failed_login_attempts = Column(Integer, nullable=False, default=0)

    verification_token = Column(String(255), nullable=True, index=True)
    verification_expires = Column(DateTime(timezone=True), nullable=True)
    email_verified_at = Column(DateTime(timezone=True), nullable=True)
    phone_verified_at = Column(DateTime(timezone=True), nullable=True)

    password_reset_token = Column(String(255), nullable=True, index=True)
    password_reset_expires = Column(DateTime(timezone=True), nullable=True)
    last_password_change_at = Column(DateTime(timezone=True), nullable=True)

    last_login_at = Column(DateTime(timezone=True), nullable=True)
    last_login_ip = Column(String(50), nullable=True)
    last_login_user_agent = Column(String(500), nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow)
    deleted_at = Column(DateTime(timezone=True), nullable=True, index=True)

    children = relationship(
        "User",
        backref=backref("parent", remote_side=[id]),
        foreign_keys=[parent_id],
        lazy="dynamic",
    )

    __table_args__ = (
        Index("ix_users_role_active", "role", "is_active"),
    )

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email} role={self.role}>"

    @property
    def display_name(self) -> str:
        if self.full_name:
            return self.full_name
        if self.first_name or self.last_name:
            return " ".join(x for x in [self.first_name, self.last_name] if x).strip()
        if self.username:
            return self.username
        return self.email.split("@")[0]

    @property
    def is_admin(self) -> bool:
        return self.role in {
            "system_admin", "content_admin", "education_admin",
            "finance_admin", "marketing_admin", "support_admin",
        }

    def to_dict(self, include_sensitive: bool = False) -> dict:
        data = {
            "id": self.id,
            "email": self.email,
            "username": self.username,
            "full_name": self.full_name,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone": self.phone,
            "role": self.role,
            "profile_picture_url": self.profile_picture_url,
            "bio": self.bio,
            "grade_level": self.grade_level,
            "school": self.school,
            "language": self.language,
            "is_active": self.is_active,
            "is_verified": self.is_verified,
            "is_suspended": self.is_suspended,
            "suspension_reason": self.suspension_reason,
            "preferences": self.preferences,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "last_login_at": self.last_login_at.isoformat() if self.last_login_at else None,
            "display_name": self.display_name,
            "is_admin": self.is_admin,
        }
        if include_sensitive:
            data.update({
                "address": self.address, "city": self.city, "region": self.region,
                "country": self.country, "date_of_birth": str(self.date_of_birth) if self.date_of_birth else None,
                "gender": self.gender, "parent_id": self.parent_id,
                "student_id": self.student_id, "teacher_id": self.teacher_id,
                "specialization": self.specialization, "years_of_experience": self.years_of_experience,
                "additional_metadata": self.additional_metadata,
            })
        return data


__all__ = ["User"]
