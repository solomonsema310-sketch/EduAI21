# -*- coding: utf-8 -*-
"""Comprehensive verification script for all EduAI Ethiopia /api/* and /api/v1/* endpoints."""

import json
import os
import sys
import uuid

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "eduaI_ethiopia")
sys.path.insert(0, BACKEND_DIR)

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402


def verify_all_endpoints() -> list[str]:
    client = TestClient(app)
    report_lines: list[str] = ["=== EduAI Ethiopia Endpoint Verification Report ===", ""]

    # 1. Core Root & Health
    r_root = client.get("/")
    assert r_root.status_code == 200, f"GET / failed: {r_root.text}"
    report_lines.append(f"[PASS] GET / -> {r_root.status_code} ({r_root.json().get('name')})")

    r_health_legacy = client.get("/health")
    assert r_health_legacy.status_code == 200 and r_health_legacy.json().get("database") == "ok"
    report_lines.append(f"[PASS] GET /health -> {r_health_legacy.status_code} {r_health_legacy.json()}")

    r_health = client.get("/api/health")
    assert r_health.status_code == 200
    h_body = r_health.json()
    assert h_body.get("database") == "Connect DB!"
    report_lines.append(
        f"[PASS] GET /api/health -> {r_health.status_code} | DB={h_body.get('database')} | "
        f"Subjects={h_body.get('subjects_count')} | Questions={h_body.get('questions_count')}"
    )

    r_const = client.get("/api/v1/constants")
    assert r_const.status_code == 200
    report_lines.append(f"[PASS] GET /api/v1/constants -> {r_const.status_code}")

    # 2. Subjects & Notes
    r_subj = client.get("/api/subjects")
    assert r_subj.status_code == 200
    subj_items = r_subj.json()["data"]["items"]
    full_60_subjects = [s["subject"] for s in subj_items if s.get("has_60_question_exam")]
    assert len(full_60_subjects) == 13, f"Expected 13 60-Q subjects, got {len(full_60_subjects)}: {full_60_subjects}"
    report_lines.append(
        f"[PASS] GET /api/subjects -> {len(subj_items)} subjects, {len(full_60_subjects)} with 60Q exam"
    )

    r_notes = client.get("/api/notes/Mathematics")
    assert r_notes.status_code == 200
    assert r_notes.json()["data"]["total_units"] >= 1
    report_lines.append(
        f"[PASS] GET /api/notes/Mathematics -> {r_notes.status_code} "
        f"({r_notes.json()['data']['total_units']} lessons)"
    )

    # 3. Signup & Login
    uid = uuid.uuid4().hex[:8]
    email = f"verify_{uid}@eduai.et"
    password = "VerifyPass123!"
    r_signup = client.post(
        "/api/auth/signup",
        json={
            "full_name": "Verification Student",
            "email": email,
            "password": password,
            "grade_level": "Grade 12",
        },
    )
    assert r_signup.status_code == 201, f"Signup failed: {r_signup.text}"
    report_lines.append(f"[PASS] POST /api/auth/signup -> {r_signup.status_code} ({email})")

    r_login = client.post("/api/auth/login", json={"email": email, "password": password})
    assert r_login.status_code == 200, f"Login failed: {r_login.text}"
    token = r_login.json()["data"]["access_token"]
    assert token
    headers = {"Authorization": f"Bearer {token}"}
    report_lines.append(f"[PASS] POST /api/auth/login -> {r_login.status_code} (JWT issued)")

    # 4. Protected route enforcement (401 without token)
    assert client.get("/api/exams/Physics").status_code == 401
    assert client.get("/api/results").status_code == 401
    report_lines.append("[PASS] Auth Guard -> Unauthenticated access blocked (401)")

    # 5. 60-Question Randomized Exam Retrieval for All Subjects (Spot-check all 13!)
    sampled_exam = None
    for subj in full_60_subjects:
        r_ex = client.get(f"/api/exams/{subj}", headers=headers)
        assert r_ex.status_code == 200, f"Failed GET /api/exams/{subj}: {r_ex.text}"
        ex_data = r_ex.json()["data"]
        assert ex_data["total_questions"] == 60, f"{subj} returned {ex_data['total_questions']} questions"
        assert all("correct_answer" not in q for q in ex_data["questions"])
        if subj == "Physics":
            sampled_exam = ex_data
    report_lines.append(
        f"[PASS] GET /api/exams/<subject> -> All {len(full_60_subjects)} subjects served 60 randomized questions (keys hidden)"
    )

    # 6. Exam Grading & Persistence
    assert sampled_exam is not None
    answers = {str(q["id"]): "b" for q in sampled_exam["questions"]}
    r_sub = client.post(
        "/api/exams/submit",
        headers=headers,
        json={"subject": "Physics", "answers": answers, "time_spent_seconds": 180},
    )
    assert r_sub.status_code == 200, f"Submit failed: {r_sub.text}"
    sub_data = r_sub.json()["data"]
    assert sub_data["total_questions"] == 60
    assert len(sub_data["breakdown"]) == 60
    report_lines.append(
        f"[PASS] POST /api/exams/submit -> Graded {sub_data['score']}/{sub_data['total_marks']} "
        f"({sub_data['percentage']}%)"
    )

    # 7. Student Results Retrieval
    r_res = client.get("/api/results", headers=headers)
    assert r_res.status_code == 200
    assert r_res.json()["data"]["total"] >= 1
    report_lines.append(f"[PASS] GET /api/results -> {r_res.status_code} ({r_res.json()['data']['total']} saved attempt)")

    # 8. AI Tutor, Explain & Study Plan
    first_qid = sampled_exam["questions"][0]["id"]
    r_exp = client.post(
        "/api/ai/explain",
        headers=headers,
        json={"question_id": first_qid, "student_answer": "a"},
    )
    assert r_exp.status_code == 200 and r_exp.json()["data"].get("explanation")
    report_lines.append(f"[PASS] POST /api/ai/explain -> {r_exp.status_code}")

    r_plan = client.post(
        "/api/ai/study-plan",
        headers=headers,
        json={"weekly_hours": 10, "target_grade": "Grade 12 EUEE"},
    )
    assert r_plan.status_code == 200 and r_plan.json()["data"].get("recommended_schedule")
    report_lines.append(f"[PASS] POST /api/ai/study-plan -> {r_plan.status_code}")

    r_tutor = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={"message": "Explain Newton's second law", "subject": "Physics", "grade_level": "Grade 12"},
    )
    assert r_tutor.status_code == 200 and r_tutor.json()["data"].get("response")
    report_lines.append(f"[PASS] POST /api/v1/ai/tutor -> {r_tutor.status_code}")

    report_lines.append("")
    report_lines.append("=== ALL ENDPOINTS VERIFIED SUCCESSFULLY! ===")
    return report_lines


if __name__ == "__main__":
    lines = verify_all_endpoints()
    output = "\n".join(lines)
    print(output)
    with open(os.path.join(BASE_DIR, "verify_result.txt"), "w", encoding="utf-8") as fh:
        fh.write(output + "\n")
