import sys
import os
import json
import urllib.request
import urllib.parse
import urllib.error

BASE = "http://127.0.0.1:8000"
PASS = 0
FAIL = 0
results = []


def section(title):
    print(f"\n{'='*60}\n  {title}\n{'='*60}")


def log(name, resp_or_err, expected_status=None, extra_ok_check=None):
    global PASS, FAIL
    import urllib.error as _ue
    is_http_err = isinstance(resp_or_err, _ue.HTTPError)
    if isinstance(resp_or_err, Exception) and not is_http_err:
        FAIL += 1
        results.append(("FAIL", name, f"EXCEPTION: {type(resp_or_err).__name__}: {resp_or_err}"))
        print(f"  [FAIL]  {name}")
        print(f"          {type(resp_or_err).__name__}: {resp_or_err}")
        return None
    status = resp_or_err.status
    body_raw = resp_or_err.read()
    try:
        body = body_raw.decode("utf-8", errors="replace")
    except Exception:
        body = str(body_raw[:300])
    try:
        data = json.loads(body) if body else None
    except Exception:
        data = body[:200] if isinstance(body, str) else None

    ok = True
    reason = ""
    if expected_status is not None:
        if isinstance(expected_status, (list, tuple)):
            if status not in expected_status:
                ok = False
                reason = f"status {status} not in {expected_status}"
        else:
            if status != expected_status:
                ok = False
                reason = f"expected status {expected_status}, got {status}"
    if ok and extra_ok_check is not None:
        try:
            if not extra_ok_check(data):
                ok = False
                reason = "custom check failed"
        except Exception as e:
            ok = False
            reason = f"check error: {e}"

    if ok:
        PASS += 1
        results.append(("PASS", name, f"HTTP {status}"))
        print(f"  [PASS]  {name} -> HTTP {status}")
    else:
        FAIL += 1
        preview = str(data)[:200] if data else body[:200]
        results.append(("FAIL", name, f"HTTP {status} | {reason} | {preview}"))
        print(f"  [FAIL]  {name} -> HTTP {status}")
        print(f"          Reason: {reason}")
        print(f"          Body:   {preview}")
    return data


def http(method, path, headers=None, data=None, params=None):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    body = None
    hdrs = {"Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    if data is not None:
        if isinstance(data, dict) and hdrs.get("Content-Type") == "application/x-www-form-urlencoded":
            body = urllib.parse.urlencode(data).encode()
        elif isinstance(data, dict):
            body = json.dumps(data).encode()
            hdrs["Content-Type"] = "application/json"
        elif isinstance(data, str):
            body = data.encode()
    req = urllib.request.Request(url, data=body, method=method, headers=hdrs)
    try:
        return urllib.request.urlopen(req, timeout=15)
    except urllib.error.HTTPError as e:
        return e


# ============================================================
# STEP 1: Server alive
# ============================================================
section("1. SERVER & PUBLIC ENDPOINTS")
try:
    health = http("GET", "/health")
    d = log("/health", health, 200, lambda d: d.get("status") == "healthy" and d.get("database") == "ok")

    root = http("GET", "/", headers={"Accept": "text/html"})
    root_ct = getattr(root, 'headers', {}).get('Content-Type', '') if not isinstance(root, Exception) else ''
    log("GET / (HTML)", root, 200, lambda x: 'text/html' in root_ct)

    root_json = http("GET", "/", headers={"Accept": "application/json"})
    d2 = log("GET / (JSON)", root_json, 200, lambda d: d.get("name") and d.get("version"))

    constants = http("GET", "/api/v1/constants")
    log("GET /constants", constants, 200, lambda d: d.get("success") and "roles" in d.get("data", {}))

    docs = http("GET", "/docs")
    log("GET /docs", docs, 200)

    openapi = http("GET", "/api/v1/openapi.json")
    log("GET /openapi.json", openapi, 200, lambda d: (d or {}).get("openapi") and "paths" in (d or {}))
except Exception as e:
    print(f"FATAL: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)


# ============================================================
# STEP 2: AUTH FLOW
# ============================================================
section("2. AUTHENTICATION FLOW")

import random
rand = random.randint(1000, 9999)
user_email = f"testuser{rand}@example.com"
user_pass = "StrongPass@2024"
user_name = f"Test User {rand}"

register = http("POST", "/api/v1/auth/register", data={
    "email": user_email,
    "password": user_pass,
    "full_name": user_name,
    "role": "student",
})
d_reg = log("POST /auth/register (new student)", register, [200, 201],
            lambda d: ("access_token" in d) or ("success" in d and "data" in d and "access_token" in d["data"]))

access_token = None
refresh_token = None
if d_reg:
    access_token = d_reg.get("access_token") or (d_reg.get("data") or {}).get("access_token")
    refresh_token = d_reg.get("refresh_token") or (d_reg.get("data") or {}).get("refresh_token")

login = http("POST", "/api/v1/auth/login",
             data={"username": user_email, "password": user_pass},
             headers={"Content-Type": "application/x-www-form-urlencoded"})
d_login = log("POST /auth/login (form-urlencoded)", login, 200,
              lambda d: "access_token" in d or ("data" in d and "access_token" in d["data"]))

if d_login and not access_token:
    access_token = d_login.get("access_token") or (d_login.get("data") or {}).get("access_token")
    refresh_token = d_login.get("refresh_token") or (d_login.get("data") or {}).get("refresh_token")

auth_header = {"Authorization": f"Bearer {access_token}"} if access_token else {"Authorization": "Bearer invalid"}

me_resp = http("GET", "/api/v1/auth/me", headers=auth_header)
log("GET /auth/me", me_resp, [200, 401, 403])

bad_login = http("POST", "/api/v1/auth/login",
                 data={"username": "nobody@nowhere.com", "password": "wrong123"},
                 headers={"Content-Type": "application/x-www-form-urlencoded"})
log("POST /auth/login (bad creds -> 401)", bad_login, 401)

reset_req = http("POST", "/api/v1/auth/password-reset-request", data={"email": "any@any.com"})
log("POST /auth/password-reset-request", reset_req, [200, 201, 202, 400, 422])


# ============================================================
# STEP 3: COURSES
# ============================================================
section("3. COURSE ENDPOINTS")

courses = http("GET", "/api/v1/courses")
log("GET /courses (public)", courses, 200)

featured = http("GET", "/api/v1/courses/featured")
log("GET /courses/featured", featured, [200])

trending = http("GET", "/api/v1/courses/trending")
log("GET /courses/trending", trending, [200])

course_nf = http("GET", "/api/v1/courses/99999")
log("GET /courses/99999 (404/422)", course_nf, [404, 422])

create_no_auth = http("POST", "/api/v1/courses", data={"title": "No Auth Test"})
log("POST /courses (no auth -> 401/403)", create_no_auth, [401, 403])


# ============================================================
# STEP 4: EXAMS
# ============================================================
section("4. EXAM ENDPOINTS")

quizzes = http("GET", "/api/v1/exams/quizzes", headers={"Authorization": "Bearer X"})
log("GET /exams/quizzes (auth check)", quizzes, [200, 401, 403, 404])

quiz_nf = http("GET", "/api/v1/exams/quizzes/99999")
log("GET /exams/quizzes/99999", quiz_nf, [404, 401, 403, 422])


# ============================================================
# STEP 5: USER ENDPOINTS
# ============================================================
section("5. USER ENDPOINTS")

my_enrollments = http("GET", "/api/v1/users/me/enrollments", headers=auth_header)
log("GET /users/me/enrollments", my_enrollments, [200, 401, 403])

my_grades = http("GET", "/api/v1/users/me/grades", headers=auth_header)
log("GET /users/me/grades", my_grades, [200, 401, 403])

my_notifs = http("GET", "/api/v1/users/me/notifications", headers=auth_header)
log("GET /users/me/notifications", my_notifs, [200, 401, 403])

me_no_auth = http("GET", "/api/v1/users/me")
log("GET /users/me (no auth -> 401)", me_no_auth, [401, 403])


# ============================================================
# STEP 6: ADMIN (no-auth guard)
# ============================================================
section("6. ADMIN ENDPOINTS (no-auth guard)")

admin_overview = http("GET", "/api/v1/admin/overview")
log("GET /admin/overview (no auth -> 401/403)", admin_overview, [401, 403])

admin_users = http("GET", "/api/v1/admin/users")
log("GET /admin/users (no auth -> 401/403)", admin_users, [401, 403])

admin_payments = http("GET", "/api/v1/admin/payments")
log("GET /admin/payments (no auth -> 401/403)", admin_payments, [401, 403])


# ============================================================
# STEP 7: ADMIN LOGIN + ACCESS
# ============================================================
section("7. SYSTEM ADMIN LOGIN + ACCESS")

admin_login = http("POST", "/api/v1/auth/login",
                   data={"username": "admin@eduai-ethiopia.com", "password": "Admin@EduAI2024"},
                   headers={"Content-Type": "application/x-www-form-urlencoded"})
d_admin = log("POST /auth/login (admin@eduai...)", admin_login, 200,
              lambda d: "access_token" in d or ("data" in d and "access_token" in d["data"]))

admin_tok = None
if d_admin:
    admin_tok = d_admin.get("access_token") or (d_admin.get("data") or {}).get("access_token")
admin_hdr = {"Authorization": f"Bearer {admin_tok}"} if admin_tok else {"Authorization": "Bearer bad"}

if admin_tok:
    admin_me = http("GET", "/api/v1/auth/me", headers=admin_hdr)
    log("GET /auth/me (admin role)", admin_me, 200,
        lambda d: (d or {}).get("role") == "system_admin"
        or ((d or {}).get("data") or {}).get("role") == "system_admin"
        or ((d or {}).get("data") or {}).get("user", {}).get("role") == "system_admin"
        or ((d or {}).get("user") or {}).get("role") == "system_admin")

    ov = http("GET", "/api/v1/admin/overview", headers=admin_hdr)
    log("GET /admin/overview (admin)", ov, 200)

    us = http("GET", "/api/v1/admin/users", headers=admin_hdr, params={"page": 1, "per_page": 5})
    log("GET /admin/users (admin paginated)", us, 200)

    fin = http("GET", "/api/v1/admin/analytics/financials", headers=admin_hdr)
    log("GET /admin/analytics/financials (admin)", fin, [200, 404])

    growth = http("GET", "/api/v1/admin/analytics/growth", headers=admin_hdr)
    log("GET /admin/analytics/growth (admin)", growth, [200, 404])


# ============================================================
# SUMMARY
# ============================================================
print(f"\n\n{'='*60}")
print(f"  FUNCTIONAL TEST SUMMARY: {PASS} PASSED, {FAIL} FAILED")
print(f"{'='*60}")

if FAIL:
    print("\nFailed tests:")
    for status, name, detail in results:
        if status == "FAIL":
            print(f"  [FAIL] {name}")
            print(f"         {detail}")

sys.exit(0 if FAIL == 0 else 1)
