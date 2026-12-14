from typing import Optional, Any
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from database.repositories import UserRepository, BaseRepository
from models.user import User
from utils.validators import (
    validate_email,
    validate_password_strength,
    validate_role,
    validate_phone,
    validate_string_length,
    validate_grade_level,
)


class UserService:
    def __init__(self):
        self.user_repo = UserRepository()

    def get_user(self, db: Session, user_id: int) -> Optional[User]:
        return self.user_repo.get_by_id(db, user_id)

    def get_user_by_email(self, db: Session, email: str) -> Optional[User]:
        email = validate_email(email)
        return self.user_repo.get_by_email(db, email)

    def get_user_by_username(self, db: Session, username: str) -> Optional[User]:
        return self.user_repo.get_by_username(db, username)

    def get_all_users(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 50,
        role: Optional[str] = None,
        is_active: Optional[bool] = None,
        search: Optional[str] = None,
    ) -> dict:
        filters: dict[str, Any] = {}
        if role is not None:
            filters["role"] = validate_role(role)
        if is_active is not None:
            filters["is_active"] = is_active
        if search:
            return self.search_users(
                db, search, page=page, page_size=page_size, role=role,
            )
        return self.user_repo.paginate(
            db, page, page_size, filters=filters,
            order_by="created_at", order="desc",
        )

    def search_users(
        self,
        db: Session,
        query: str,
        page: int = 1,
        page_size: int = 50,
        role: Optional[str] = None,
    ) -> dict:
        filters = {}
        if role:
            filters["role"] = validate_role(role)
        results = self.user_repo.search_users(
            db, query, skip=(page - 1) * page_size, limit=page_size,
            extra_filters=filters,
        )
        all_results = self.user_repo.search_users(db, query, extra_filters=filters)
        total = len(all_results)
        total_pages = (total + page_size - 1) // page_size if page_size > 0 else 1
        return {
            "items": results,
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
        }

    def update_profile(
        self,
        db: Session,
        user_id: int,
        update_data: dict,
    ) -> Optional[User]:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        safe_fields = {
            "full_name", "first_name", "last_name", "username", "phone",
            "address", "city", "region", "country", "profile_picture_url",
            "bio", "date_of_birth", "gender", "grade_level", "school",
            "student_id", "teacher_id", "specialization", "years_of_experience",
            "language", "timezone", "parent_id", "preferences", "additional_metadata",
        }
        safe_update: dict[str, Any] = {}
        for field, value in update_data.items():
            if field not in safe_fields:
                continue
            if field == "phone" and value is not None:
                value = validate_phone(value)
            if field == "grade_level" and value is not None:
                value = validate_grade_level(value)
            if field == "bio" and value is not None:
                validate_string_length(value, "bio", max_length=2000, min_length=0)
            if field == "full_name" and value is not None:
                validate_string_length(value, "full_name", max_length=200, min_length=0)
            safe_update[field] = value
        safe_update["updated_at"] = datetime.now(timezone.utc)
        return self.user_repo.update(db, user, safe_update)

    def suspend_user(
        self,
        db: Session,
        user_id: int,
        reason: Optional[str] = None,
        suspended_by: Optional[int] = None,
    ) -> Optional[User]:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        return self.user_repo.update(db, user, {
            "is_suspended": True,
            "suspension_reason": reason,
            "updated_at": datetime.now(timezone.utc),
        })

    def unsuspend_user(self, db: Session, user_id: int) -> Optional[User]:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        return self.user_repo.update(db, user, {
            "is_suspended": False,
            "suspension_reason": None,
            "updated_at": datetime.now(timezone.utc),
        })

    def deactivate_user(self, db: Session, user_id: int) -> Optional[User]:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        return self.user_repo.update(db, user, {
            "is_active": False,
            "updated_at": datetime.now(timezone.utc),
        })

    def activate_user(self, db: Session, user_id: int) -> Optional[User]:
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        return self.user_repo.update(db, user, {
            "is_active": True,
            "updated_at": datetime.now(timezone.utc),
        })

    def delete_user(
        self, db: Session, user_id: int, soft_delete: bool = True
    ) -> bool:
        result = self.user_repo.delete(db, user_id, soft_delete=soft_delete)
        return result is not None

    def change_user_role(
        self, db: Session, user_id: int, new_role: str,
    ) -> Optional[User]:
        new_role = validate_role(new_role)
        user = self.user_repo.get_by_id(db, user_id)
        if not user:
            return None
        return self.user_repo.update(db, user, {
            "role": new_role,
            "updated_at": datetime.now(timezone.utc),
        })

    def get_user_role(self, db: Session, user_id: int) -> Optional[str]:
        user = self.get_user(db, user_id)
        return getattr(user, "role", None) if user else None

    def get_users_by_role(
        self, db: Session, role: str, limit: int = 1000,
    ) -> list:
        role = validate_role(role)
        return self.user_repo.get_by_role(db, role, limit=limit)

    def link_parent_to_child(
        self, db: Session, parent_id: int, child_id: int,
    ) -> bool:
        parent = self.user_repo.get_by_id(db, parent_id)
        child = self.user_repo.get_by_id(db, child_id)
        if not parent or not child:
            return False
        child.parent_id = parent_id
        child.updated_at = datetime.now(timezone.utc)
        db.add(child)
        db.commit()
        return True

    def get_children(self, db: Session, parent_id: int) -> list:
        return self.user_repo.get_all_by_field(db, "parent_id", parent_id)

    def exists(self, db: Session, user_id: int) -> bool:
        return self.user_repo.exists(db, user_id)

    def bulk_update_preferences(
        self, db: Session, user_id: int, preferences: dict,
    ) -> Optional[User]:
        user = self.get_user(db, user_id)
        if not user:
            return None
        current_prefs = getattr(user, "preferences", None) or {}
        if isinstance(current_prefs, dict):
            current_prefs.update(preferences)
        else:
            current_prefs = preferences
        return self.user_repo.update(db, user, {
            "preferences": current_prefs,
            "updated_at": datetime.now(timezone.utc),
        })

    def create_user_by_admin(
        self,
        db: Session,
        email: str,
        password: str,
        role: str = "student",
        full_name: Optional[str] = None,
        created_by: Optional[int] = None,
    ) -> User:
        from services.auth_service import AuthService
        auth_svc = AuthService()
        user = auth_svc.register_user(
            db,
            email=email,
            password=password,
            role=role,
            full_name=full_name,
        )
        user.is_verified = True
        user.verification_token = None
        user.verification_expires = None
        user.email_verified_at = datetime.now(timezone.utc)
        if created_by:
            user.additional_metadata = (getattr(user, "additional_metadata", None) or {})
            if isinstance(user.additional_metadata, dict):
                user.additional_metadata["created_by_admin"] = created_by
        db.add(user)
        db.commit()
        db.refresh(user)
        return user


user_service = UserService()
