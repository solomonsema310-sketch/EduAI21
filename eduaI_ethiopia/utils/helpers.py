import os
import re
import uuid
import math
import json
import secrets
import random
import hashlib
from datetime import datetime, timezone
from typing import Optional, Any
from urllib.parse import urlparse


def generate_transaction_id(prefix: str = "TXN") -> str:
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    rand = secrets.token_hex(6).upper()
    return f"{prefix}_{ts}_{rand}"


def format_currency(
    amount: float, currency: str = "ETB", locale: Optional[str] = None
) -> str:
    symbols = {"ETB": "Br", "USD": "$", "EUR": "€", "GBP": "£", "KES": "KSh", "UGX": "USh", "TZS": "TSh"}
    symbol = symbols.get(currency, currency)
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        amount = 0.0
    formatted = f"{amount:,.2f}"
    return f"{symbol} {formatted}"


def generate_slug(text: str, max_length: int = 100) -> str:
    if not text:
        text = str(uuid.uuid4())[:8]
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    if not text:
        text = hashlib.md5(str(uuid.uuid4()).encode()).hexdigest()[:8]
    suffix = ""
    if max_length and len(text) > max_length:
        suffix = text[max_length:] if len(text) > max_length else ""
        text = text[:max_length]
        if suffix and not text.endswith("-"):
            text = text[:-1] if text else text
    return text.strip("-") or "untitled"


def generate_unique_filename(original_filename: str) -> str:
    if not original_filename:
        return f"{uuid.uuid4().hex}"
    _, ext = os.path.splitext(original_filename)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    rand = secrets.token_hex(4)
    return f"{ts}_{rand}{ext.lower()}"


def paginate(
    items: list,
    page: int = 1,
    page_size: int = 50,
) -> dict:
    page = max(1, int(page or 1))
    page_size = max(1, int(page_size or 50))
    total = len(items) if items else 0
    total_pages = math.ceil(total / page_size) if total > 0 else 1
    start = (page - 1) * page_size
    end = start + page_size
    page_items = list(items[start:end]) if items else []
    return {
        "items": page_items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }


def calculate_percentage(part: float, whole: float, precision: int = 2) -> float:
    if not whole or whole == 0:
        return 0.0
    try:
        return round((float(part) / float(whole)) * 100, precision)
    except (TypeError, ValueError):
        return 0.0


def calculate_average(values: list[float], precision: int = 2) -> float:
    if not values:
        return 0.0
    try:
        nums = [float(v) for v in values if v is not None]
    except (TypeError, ValueError):
        return 0.0
    if not nums:
        return 0.0
    return round(sum(nums) / len(nums), precision)


def generate_verification_code(length: int = 32, numeric: bool = False) -> str:
    length = max(4, int(length or 4))
    if numeric:
        digits = "0123456789"
        code = "".join(secrets.choice(digits) for _ in range(length))
        if code[0] == "0":
            code = secrets.choice("123456789") + code[1:]
        return code
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def mask_email(email: str) -> str:
    if "@" not in email:
        return email
    local, domain = email.split("@", 1)
    if len(local) >= 2:
        masked_local = local[:2] + "*" * max(0, len(local) - 2)
    else:
        masked_local = local[0] + "*" * max(0, len(local) - 1) if len(local) >= 1 else "*"
    domain_parts = domain.split(".")
    masked_domain_parts = []
    for i, part in enumerate(domain_parts):
        if i == len(domain_parts) - 1:
            masked_domain_parts.append("*" * len(part))
        else:
            if len(part) >= 1:
                masked_domain_parts.append(part[0] + "*" * max(0, len(part) - 1))
            else:
                masked_domain_parts.append("*")
    masked_domain = ".".join(masked_domain_parts)
    return f"{masked_local}@{masked_domain}"


def mask_phone(phone: str) -> str:
    if len(phone) < 7:
        return "*" * len(phone)
    visible_prefix = min(6, len(phone))
    visible_suffix = min(2, len(phone) - visible_prefix)
    stars_count = 6
    if visible_suffix > 0:
        return phone[:visible_prefix] + "*" * stars_count + phone[-visible_suffix:]
    return phone[:visible_prefix] + "*" * stars_count


def is_json_serializable(obj: Any) -> bool:
    try:
        json.dumps(obj)
        return True
    except (TypeError, ValueError):
        return False


def model_to_dict(obj, exclude: Optional[list[str]] = None) -> dict:
    exclude = exclude or []
    if hasattr(obj, "__dict__"):
        data = {}
        for key, value in obj.__dict__.items():
            if key.startswith("_sa_") or key in exclude:
                continue
            if isinstance(value, datetime):
                data[key] = value.isoformat()
            elif hasattr(value, "__dict__") and not isinstance(value, (str, int, float, bool, list, dict)):
                data[key] = model_to_dict(value, exclude)
            else:
                data[key] = value
        return data
    return {}


def random_color() -> str:
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


def generate_otp(length: int = 6, expiry_minutes: int = 5) -> str | tuple[str, datetime]:
    code = generate_verification_code(length, numeric=True)
    expires_at = datetime.now(timezone.utc).timestamp() + (expiry_minutes * 60)
    return code


def is_valid_url(url: str, allow_localhost: bool = True) -> bool:
    if not url or not isinstance(url, str):
        return False
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False
        if not parsed.netloc:
            return False
        if not allow_localhost:
            host = parsed.hostname or ""
            if host in ("localhost", "127.0.0.1", "::1") or host.endswith(".local"):
                return False
        return True
    except Exception:
        return False


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def hash_string(text: str, algorithm: str = "sha256") -> str:
    text_bytes = str(text or "").encode("utf-8")
    h = hashlib.new(algorithm)
    h.update(text_bytes)
    return h.hexdigest()


def deep_merge_dicts(base: dict, override: dict) -> dict:
    result = dict(base) if base else {}
    if not override:
        return result
    for k, v in override.items():
        if (
            k in result
            and isinstance(result[k], dict)
            and isinstance(v, dict)
        ):
            result[k] = deep_merge_dicts(result[k], v)
        else:
            result[k] = v
    return result


def safe_get(obj: Any, path: str, default: Any = None, sep: str = ".") -> Any:
    if obj is None:
        return default
    current = obj
    for part in path.split(sep):
        if current is None:
            return default
        if isinstance(current, dict):
            current = current.get(part)
        elif hasattr(current, part):
            current = getattr(current, part)
        else:
            return default
    return current if current is not None else default


def chunk_list(lst: list, chunk_size: int) -> list[list]:
    if not lst:
        return []
    chunk_size = max(1, int(chunk_size or 1))
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


__all__ = [
    "generate_transaction_id", "format_currency", "generate_slug",
    "generate_unique_filename", "paginate", "calculate_percentage",
    "calculate_average", "generate_verification_code", "mask_email",
    "mask_phone", "is_json_serializable", "model_to_dict", "random_color",
    "generate_otp", "is_valid_url", "truncate_text", "hash_string",
    "deep_merge_dicts", "safe_get", "chunk_list",
]
