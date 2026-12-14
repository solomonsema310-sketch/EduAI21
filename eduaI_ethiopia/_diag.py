import sys
import traceback

sys.path.insert(0, r"C:\Users\aaa\Desktop\EduAI21\eduaI_ethiopia")

from database.connection import init_db, SessionLocal

try:
    init_db()
    print("init_db: OK")
except Exception as e:
    print("init_db FAIL:", type(e).__name__, e)
    traceback.print_exc()

from services.notification_service import notification_service

db = SessionLocal()
try:
    notification_service.get_unread_count(db, 1)
    print("unread_count: OK")
except Exception as e:
    print("unread_count FAIL:", type(e).__name__, e)

from services.exam_service import exam_service

try:
    exam_service.get_course_grades(db, 1)
    print("get_course_grades: OK")
except Exception as e:
    print("get_course_grades FAIL:", type(e).__name__, e)

from services.user_service import user_service

try:
    user_service.get_users_by_role(db, "student", limit=5)
    print("get_users_by_role: OK")
except Exception as e:
    print("get_users_by_role FAIL:", type(e).__name__, e)

try:
    user_service.search_users(db, "a", role="student")
    print("search_users: OK")
except Exception as e:
    print("search_users FAIL:", type(e).__name__, e)

from services.payment_service import payment_service

try:
    payment_service.get_payments_by_status(db, "pending", limit=5)
    print("get_payments_by_status: OK")
except Exception as e:
    print("get_payments_by_status FAIL:", type(e).__name__, e)

from fastapi.testclient import TestClient
from main import app

c = TestClient(app)
r = c.get("/")
print("GET /", r.status_code)
r = c.get("/health")
print("GET /health", r.status_code)

from actors.actor_factory import get_actor_for_user


class U:
    id = 1
    role = "teacher"
    is_active = True
    display_name = "T"


t = get_actor_for_user(U())
needed = [
    "create_course",
    "edit_course",
    "delete_course",
    "publish_course",
    "create_exam",
    "edit_exam",
    "grade_quizzes",
    "create_content",
    "view_analytics",
]
print("teacher missing:", [p for p in needed if not t.has_permission(p)])


class S:
    id = 2
    role = "student"
    is_active = True
    display_name = "S"


s = get_actor_for_user(S())
needed_s = [
    "enroll_courses",
    "take_quizzes",
    "view_own_payments",
    "view_analytics",
    "use_ai_tutor",
]
print("student missing:", [p for p in needed_s if not s.has_permission(p)])


class A:
    id = 3
    role = "system_admin"
    is_active = True
    display_name = "A"


a = get_actor_for_user(A())
needed_a = [
    "view_users",
    "manage_users",
    "view_analytics",
    "manage_payments",
    "view_all_payments",
    "manage_content",
    "approve_content",
    "manage_reports",
    "manage_roles",
]
print("admin missing:", [p for p in needed_a if not a.has_permission(p)])
print("admin panel", a.can_access_admin_panel())

try:
    from actors.user_actors.guest import Guest

    print("Guest class exists")
except Exception as e:
    print("Guest class FAIL", e)

db.close()
