ROLE_STUDENT: str = "student"
ROLE_TEACHER: str = "teacher"
ROLE_PARENT: str = "parent"
ROLE_CONTENT_CREATOR: str = "content_creator"
ROLE_SCHOOL_ADMIN: str = "school_admin"
ROLE_SYSTEM_ADMIN: str = "system_admin"
ROLE_CONTENT_ADMIN: str = "content_admin"
ROLE_EDUCATION_ADMIN: str = "education_admin"
ROLE_FINANCE_ADMIN: str = "finance_admin"
ROLE_MARKETING_ADMIN: str = "marketing_admin"
ROLE_SUPPORT_ADMIN: str = "support_admin"
ROLE_GUEST: str = "guest"

ALL_USER_ROLES: list[str] = [
    ROLE_STUDENT,
    ROLE_TEACHER,
    ROLE_PARENT,
    ROLE_CONTENT_CREATOR,
    ROLE_SCHOOL_ADMIN,
]

ALL_ADMIN_ROLES: list[str] = [
    ROLE_SYSTEM_ADMIN,
    ROLE_CONTENT_ADMIN,
    ROLE_EDUCATION_ADMIN,
    ROLE_FINANCE_ADMIN,
    ROLE_MARKETING_ADMIN,
    ROLE_SUPPORT_ADMIN,
]

ALL_ROLES: list[str] = ALL_USER_ROLES + ALL_ADMIN_ROLES + [ROLE_GUEST]

STATUS_PENDING: str = "pending"
STATUS_COMPLETED: str = "completed"
STATUS_FAILED: str = "failed"
STATUS_ACTIVE: str = "active"
STATUS_INACTIVE: str = "inactive"
STATUS_SUSPENDED: str = "suspended"
STATUS_IN_PROGRESS: str = "in_progress"
STATUS_DROPPED: str = "dropped"
STATUS_PUBLISHED: str = "published"
STATUS_DRAFT: str = "draft"
STATUS_REVIEW: str = "review"
STATUS_ENROLLED: str = "enrolled"
STATUS_PAID: str = "paid"
STATUS_REFUNDED: str = "refunded"

DIFFICULTY_EASY: str = "easy"
DIFFICULTY_MEDIUM: str = "medium"
DIFFICULTY_HARD: str = "hard"
DIFFICULTY_EXPERT: str = "expert"

SUPPORTED_CURRENCIES: set[str] = {"ETB", "USD", "EUR", "GBP", "KES", "UGX", "TZS"}
DEFAULT_CURRENCY: str = "ETB"

QUESTION_TYPES: set[str] = {
    "multiple_choice",
    "true_false",
    "short_answer",
    "essay",
    "fill_in_the_blank",
    "matching",
    "ordering",
}

PAYMENT_METHODS: list[str] = ["telebirr", "cbebirr", "hellocash", "mpesa", "stripe", "paypal", "bank_transfer"]

PAYMENT_STATUSES: list[str] = [STATUS_PENDING, STATUS_COMPLETED, STATUS_FAILED, "refunded", "cancelled", "expired"]

NOTIFICATION_CHANNELS: list[str] = ["in_app", "email", "sms", "push"]

ENROLLMENT_STATUSES: list[str] = ["not_started", "in_progress", STATUS_COMPLETED, "dropped"]

QUIZ_ATTEMPT_STATUSES: list[str] = [STATUS_PENDING, "started", STATUS_COMPLETED, "graded"]

MAX_PASSWORD_LENGTH: int = 128
MIN_PASSWORD_LENGTH: int = 8

GRADE_LEVELS: list[str] = [
    "Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5", "Grade 6",
    "Grade 7", "Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12",
    "University", "Adult Learning", "Professional Certification",
]

LANGUAGES: list[str] = ["en", "am", "or", "ti", "so", "aa"]

REGIONS_ETHIOPIA: list[str] = [
    "Addis Ababa", "Dire Dawa", "Harari", "Tigray", "Afar", "Amhara",
    "Oromia", "Somali", "Benishangul-Gumuz", "SNNPR", "Gambela", "Sidama",
    "Southwest Ethiopia", "Central Ethiopia",
]

__all__ = [
    "ROLE_STUDENT", "ROLE_TEACHER", "ROLE_PARENT", "ROLE_CONTENT_CREATOR",
    "ROLE_SCHOOL_ADMIN", "ROLE_SYSTEM_ADMIN", "ROLE_CONTENT_ADMIN",
    "ROLE_EDUCATION_ADMIN", "ROLE_FINANCE_ADMIN", "ROLE_MARKETING_ADMIN",
    "ROLE_SUPPORT_ADMIN", "ROLE_GUEST",
    "ALL_ROLES", "ALL_USER_ROLES", "ALL_ADMIN_ROLES",
    "STATUS_PENDING", "STATUS_COMPLETED", "STATUS_FAILED",
    "STATUS_ACTIVE", "STATUS_INACTIVE", "STATUS_SUSPENDED",
    "STATUS_IN_PROGRESS", "STATUS_DROPPED", "STATUS_PUBLISHED",
    "STATUS_DRAFT", "STATUS_REVIEW", "STATUS_ENROLLED", "STATUS_PAID",
    "STATUS_REFUNDED",
    "DIFFICULTY_EASY", "DIFFICULTY_MEDIUM", "DIFFICULTY_HARD", "DIFFICULTY_EXPERT",
    "SUPPORTED_CURRENCIES", "DEFAULT_CURRENCY", "QUESTION_TYPES",
    "PAYMENT_METHODS", "PAYMENT_STATUSES", "NOTIFICATION_CHANNELS",
    "ENROLLMENT_STATUSES", "QUIZ_ATTEMPT_STATUSES",
    "MAX_PASSWORD_LENGTH", "MIN_PASSWORD_LENGTH",
    "GRADE_LEVELS", "LANGUAGES", "REGIONS_ETHIOPIA",
]
