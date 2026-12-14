import re
from typing import Optional, Any
from fastapi import HTTPException, status

try:
    from email_validator import validate_email as _validate_email, EmailNotValidError
except Exception:  # pragma: no cover
    try:
        from email_validator import validate_email as _validate_email, EmailNotValidError
    except Exception:
        _validate_email = None
        class EmailNotValidError(Exception):
            pass

from utils.constants import (
    SUPPORTED_CURRENCIES,
    ALL_ROLES,
    QUESTION_TYPES,
    MIN_PASSWORD_LENGTH,
    MAX_PASSWORD_LENGTH,
    GRADE_LEVELS,
)


def validate_email(email: str) -> str:
    try:
        if _validate_email is not None:
            valid = _validate_email(email, check_deliverability=False)
            return valid.normalized.lower()
    except EmailNotValidError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=f"Invalid email format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        if "@" not in str(email) or "." not in str(email).split("@")[-1]:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=f"Invalid email format: {e}"
            )
    return str(email).strip().lower()


def validate_password_strength(password: str) -> str:
    if not password or not isinstance(password, str):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password is required."
        )
    if len(password) < MIN_PASSWORD_LENGTH:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Password must be at least {MIN_PASSWORD_LENGTH} characters long."
        )
    if len(password) > MAX_PASSWORD_LENGTH:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Password cannot exceed {MAX_PASSWORD_LENGTH} characters."
        )
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    if not has_upper:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must contain at least one uppercase letter."
        )
    if not has_lower:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must contain at least one lowercase letter."
        )
    if not has_digit:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must contain at least one digit."
        )
    return password


def validate_role(role: str) -> str:
    if not role or not isinstance(role, str):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role is required."
        )
    role_lower = role.strip().lower()
    if role_lower not in ALL_ROLES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid role '{role}'. Valid roles are: {', '.join(sorted(ALL_ROLES))}."
        )
    return role_lower


def validate_phone(phone: str) -> str:
    phone = re.sub(r"\s+", "", phone)
    ethiopian_pattern = r"^(\+251|0)(9|7)\d{8}$"
    international_pattern = r"^\+[1-9]\d{1,14}$"
    if not re.match(ethiopian_pattern, phone) and not re.match(international_pattern, phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid phone number format. Use +251XXXXXXXXX or 0XXXXXXXXX for Ethiopia."
        )
    return phone


def validate_currency(currency: str) -> str:
    if not currency:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Currency is required."
        )
    cur = str(currency).strip().upper()
    if cur not in SUPPORTED_CURRENCIES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported currency '{currency}'. Supported: {', '.join(sorted(SUPPORTED_CURRENCIES))}."
        )
    return cur


def validate_amount(amount: Any, min_amount: float = 0.01, max_amount: float = 1_000_000_000.0) -> float:
    try:
        amt = float(amount)
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Amount must be a valid number."
        )
    if amt < min_amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Amount must be at least {min_amount}."
        )
    if amt > max_amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Amount cannot exceed {max_amount}."
        )
    return amt


def validate_pagination(
    page: Any = 1,
    page_size: Any = 50,
    max_page_size: int = 200,
) -> tuple[int, int]:
    try:
        page_int = int(page)
    except (TypeError, ValueError):
        page_int = 1
    try:
        page_size_int = int(page_size)
    except (TypeError, ValueError):
        page_size_int = 50
    page_int = max(1, page_int)
    page_size_int = max(1, min(max_page_size, page_size_int))
    return page_int, page_size_int


def validate_string_length(
    value: Optional[str],
    field_name: str,
    min_length: int = 0,
    max_length: int = 255,
    allow_none: bool = True,
) -> Optional[str]:
    if value is None:
        if not allow_none:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"{field_name} is required."
            )
        return None
    if not isinstance(value, str):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} must be a string."
        )
    if len(value) < min_length:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} must be at least {min_length} characters long."
        )
    if len(value) > max_length:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} cannot exceed {max_length} characters."
        )
    return value


def validate_positive_int(value: Any, field_name: str = "value", allow_zero: bool = False) -> int:
    try:
        v = int(value)
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} must be a valid integer."
        )
    if allow_zero:
        if v < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"{field_name} must be non-negative."
            )
    else:
        if v <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"{field_name} must be a positive integer."
            )
    return v


def validate_grade_level(grade_level: Any) -> str:
    if grade_level is None:
        return None
    if not isinstance(grade_level, str):
        gl = str(grade_level)
    else:
        gl = grade_level.strip()
    normalized_match = [g for g in GRADE_LEVELS if g.lower() == gl.lower()]
    if normalized_match:
        return normalized_match[0]
    if gl in GRADE_LEVELS:
        return gl
    try:
        num = int(gl.replace("grade", "").strip())
        candidate = f"Grade {num}"
        if candidate in GRADE_LEVELS:
            return candidate
    except (TypeError, ValueError):
        pass
    if len(gl) <= 50:
        return gl
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"Invalid grade level: {grade_level}."
    )


def validate_url(url: str, field_name: str = "URL", allow_localhost: bool = True) -> str:
    from utils.helpers import is_valid_url
    if not url:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} is required."
        )
    if not is_valid_url(url, allow_localhost=allow_localhost):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{field_name} must be a valid HTTP or HTTPS URL."
        )
    return url


def validate_question_type(q_type: str) -> str:
    if not q_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question type is required."
        )
    q = str(q_type).strip().lower()
    if q not in QUESTION_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid question type '{q_type}'. Valid: {', '.join(sorted(QUESTION_TYPES))}."
        )
    return q


__all__ = [
    "validate_email",
    "validate_password_strength",
    "validate_role",
    "validate_phone",
    "validate_currency",
    "validate_amount",
    "validate_pagination",
    "validate_string_length",
    "validate_positive_int",
    "validate_grade_level",
    "validate_url",
    "validate_question_type",
]
