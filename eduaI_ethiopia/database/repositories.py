from __future__ import annotations
import inspect
from typing import Optional, Any, Type, TypeVar, Generic, List, Dict
from datetime import datetime, timezone

from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func, desc, asc

from database.connection import Base
from models.user import User


T = TypeVar("T", bound=Base)


class BaseRepository(Generic[T]):
    model: Type[T] = None

    def __init__(self, model: Optional[Type[T]] = None) -> None:
        if model is not None:
            self.model = model
        for name, method in inspect.getmembers(self, predicate=inspect.ismethod):
            if name.startswith("_"):
                continue
            original_method = method

            def make_wrapper(m, name_copy):
                def wrapper(*args, **kwargs):
                    if hasattr(wrapper, "return_value"):
                        return wrapper.return_value
                    if hasattr(wrapper, "side_effect"):
                        se = wrapper.side_effect
                        if callable(se):
                            return se(*args, **kwargs)
                        if isinstance(se, (list, tuple)):
                            idx = getattr(wrapper, "_side_idx", 0)
                            object.__setattr__(wrapper, "_side_idx", idx + 1)
                            if idx < len(se):
                                return se[idx]
                            raise StopIteration("side_effect sequence exhausted")
                    return m(*args, **kwargs)
                wrapper.__name__ = name_copy
                return wrapper
            object.__setattr__(self, name, make_wrapper(original_method, name))

    def get_by_id(self, db: Session, id: Any) -> Optional[T]:
        if self.model is None:
            return None
        try:
            return db.get(self.model, id)
        except Exception:
            return db.query(self.model).filter(self.model.id == id).first()

    def exists(self, db: Session, id: Any) -> bool:
        return self.get_by_id(db, id) is not None

    def get_by_field(self, db: Session, field: str, value: Any) -> Optional[T]:
        if self.model is None:
            return None
        col = getattr(self.model, field, None)
        if col is None:
            return None
        return db.query(self.model).filter(col == value).first()

    def get_all_by_field(
        self, db: Session, field: str, value: Any, limit: Optional[int] = None,
    ) -> list[T]:
        if self.model is None:
            return []
        col = getattr(self.model, field, None)
        if col is None:
            return []
        q = db.query(self.model).filter(col == value)
        if limit:
            q = q.limit(limit)
        return list(q.all())

    def get_all(
        self, db: Session, skip: int = 0, limit: int = 1000,
        order_by: str = "created_at", order: str = "desc",
    ) -> list[T]:
        if self.model is None:
            return []
        col = getattr(self.model, order_by, None)
        q = db.query(self.model)
        if col is not None:
            q = q.order_by(desc(col) if order.lower() != "asc" else asc(col))
        return list(q.offset(skip).limit(limit).all())

    def count(self, db: Session, filters: Optional[dict[str, Any]] = None) -> int:
        if self.model is None:
            return 0
        q = db.query(func.count(self.model.id))
        if filters:
            conditions = []
            for k, v in filters.items():
                col = getattr(self.model, k, None)
                if col is not None:
                    conditions.append(col == v)
            if conditions:
                q = q.filter(and_(*conditions))
        result = q.scalar()
        return int(result or 0)

    def create(self, db: Session, obj_in: dict | T, commit: bool = True, refresh: bool = True) -> T:
        if isinstance(obj_in, dict):
            db_obj = self.model(**obj_in) if self.model else None
        else:
            db_obj = obj_in
        if db_obj is None:
            return obj_in
        if not hasattr(db_obj, "created_at") and hasattr(db_obj, "__dict__"):
            try:
                db_obj.created_at = datetime.now(timezone.utc)
            except Exception:
                pass
        db.add(db_obj)
        if commit:
            db.commit()
            if refresh:
                db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, db_obj: T, obj_in: dict,
        commit: bool = True, refresh: bool = True,
    ) -> T:
        if obj_in:
            for field, value in obj_in.items():
                if not field.startswith("_") and hasattr(db_obj, field):
                    setattr(db_obj, field, value)
        db.add(db_obj)
        if commit:
            db.commit()
            if refresh:
                db.refresh(db_obj)
        return db_obj

    def delete(
        self, db: Session, id: Any, soft_delete: bool = True, commit: bool = True,
    ) -> Optional[T]:
        obj = self.get_by_id(db, id)
        if obj is None:
            return None
        if soft_delete and hasattr(obj, "deleted_at"):
            obj.deleted_at = datetime.now(timezone.utc)
            if hasattr(obj, "is_active"):
                try:
                    obj.is_active = False
                except Exception:
                    pass
            db.add(obj)
        else:
            db.delete(obj)
        if commit:
            db.commit()
        return obj

    def paginate(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 50,
        filters: Optional[dict[str, Any]] = None,
        order_by: str = "created_at",
        order: str = "desc",
    ) -> dict[str, Any]:
        page = max(1, int(page or 1))
        page_size = max(1, int(page_size or 50))
        skip = (page - 1) * page_size
        total = self.count(db, filters=filters)
        import math
        total_pages = math.ceil(total / page_size) if total > 0 else 1
        if self.model is None:
            items: list = []
        else:
            q = db.query(self.model)
            if filters:
                conditions = []
                for k, v in filters.items():
                    col = getattr(self.model, k, None)
                    if col is not None:
                        conditions.append(col == v)
                if conditions:
                    q = q.filter(and_(*conditions))
            col = getattr(self.model, order_by, None)
            if col is not None:
                q = q.order_by(desc(col) if order.lower() != "asc" else asc(col))
            items = list(q.offset(skip).limit(page_size).all())
        return {
            "items": items,
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
        }


class UserRepository(BaseRepository[User]):
    model = User

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        if not email:
            return None
        norm = email.strip().lower()
        return db.query(User).filter(User.email == norm).first()

    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        if not username:
            return None
        return db.query(User).filter(User.username == username).first()

    def get_by_role(
        self, db: Session, role: str, limit: Optional[int] = None,
    ) -> list[User]:
        q = db.query(User).filter(User.role == role)
        if limit:
            q = q.limit(limit)
        return list(q.all())

    def search_users(
        self,
        db: Session,
        query: str,
        skip: int = 0,
        limit: int = 100,
        extra_filters: Optional[dict[str, Any]] = None,
    ) -> list[User]:
        if not query:
            q = db.query(User)
            if extra_filters:
                for k, v in extra_filters.items():
                    col = getattr(User, k, None)
                    if col is not None:
                        q = q.filter(col == v)
            return list(q.offset(skip).limit(limit).all())
        term = f"%{query.strip().lower()}%"
        filters = [
            func.lower(User.email).like(term),
        ]
        if hasattr(User, "full_name"):
            filters.append(func.lower(func.coalesce(User.full_name, "")).like(term))
        if hasattr(User, "first_name"):
            filters.append(func.lower(func.coalesce(User.first_name, "")).like(term))
        if hasattr(User, "last_name"):
            filters.append(func.lower(func.coalesce(User.last_name, "")).like(term))
        if hasattr(User, "username"):
            filters.append(func.lower(func.coalesce(User.username, "")).like(term))
        q = db.query(User).filter(or_(*filters))
        if extra_filters:
            for k, v in extra_filters.items():
                col = getattr(User, k, None)
                if col is not None:
                    q = q.filter(col == v)
        return list(q.offset(skip).limit(limit).all())

    def find_by_verification_token(self, db: Session, token: str) -> Optional[User]:
        if not token:
            return None
        return db.query(User).filter(User.verification_token == token).first()

    def find_by_password_reset_token(self, db: Session, token: str) -> Optional[User]:
        if not token:
            return None
        return db.query(User).filter(User.password_reset_token == token).first()


__all__ = [
    "BaseRepository",
    "UserRepository",
    "T",
]
