from __future__ import annotations

import uuid

from fastapi.testclient import TestClient

from ai.tutor import ai_tutor
from database.connection import get_db
from main import app
from models.quiz import Question, Quiz


def _register_and_login(client: TestClient) -> str:
    email = f"mobile-{uuid.uuid4().hex}@example.com"
    password = "StrongPass123!"
    registered = client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": password,
            "full_name": "Mobile Student",
            "role": "student",
        },
    )
    assert registered.status_code == 201
    response = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": password},
    )
    assert response.status_code == 200
    return response.json()["data"]["access_token"]


def _get_test_db():
    db_generator = app.dependency_overrides[get_db]()
    db = next(db_generator)
    return db, db_generator


def test_student_exam_attempt_and_results_are_scoped_to_student(client: TestClient) -> None:
    token = _register_and_login(client)
    headers = {"Authorization": f"Bearer {token}"}
    profile = client.get("/api/v1/users/me", headers=headers).json()["data"]
    progress = client.get("/api/v1/users/me/progress", headers=headers).json()["data"]
    assert progress["student_id"] == profile["id"]

    db, db_generator = _get_test_db()
    try:
        quiz = Quiz(
            title="Fractions practice",
            slug=f"fractions-{uuid.uuid4().hex}",
            subject="Mathematics",
            is_published=True,
            passing_score_percent=60,
            max_attempts=2,
            show_correct_answers=True,
            show_explanations=True,
        )
        db.add(quiz)
        db.flush()
        db.add(
            Question(
                quiz_id=quiz.id,
                question_type="multiple_choice",
                question_text="What is 2 + 2?",
                options=[
                    {"text": "3", "is_correct": False},
                    {"text": "4", "is_correct": True},
                ],
                correct_answer="4",
                explanation="Add the two numbers together.",
                marks=2,
                display_order=1,
            )
        )
        db.commit()
        quiz_id = quiz.id
    finally:
        db_generator.close()

    listing = client.get("/api/v1/exams", headers=headers)
    assert listing.status_code == 200
    assert any(item["id"] == quiz_id for item in listing.json()["data"]["items"])

    detail = client.get(f"/api/v1/exams/{quiz_id}", headers=headers)
    assert detail.status_code == 200
    question = detail.json()["data"]["questions"][0]
    assert "correct_answer" not in question
    assert all("is_correct" not in option for option in question["options"])

    dashboard = client.get("/api/v1/users/me/dashboard", headers=headers)
    assert dashboard.status_code == 200

    started = client.post(f"/api/v1/exams/{quiz_id}/attempts", headers=headers, json={})
    assert started.status_code == 201
    attempt_id = started.json()["data"]["id"]
    question_id = started.json()["data"]["questions"][0]["id"]

    checked = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/check-question",
        headers=headers,
        json={"question_id": question_id, "answer": "4"},
    )
    assert checked.status_code == 200
    checked_data = checked.json()["data"]
    assert checked_data["question_id"] == question_id
    assert checked_data["is_correct"] is True
    assert checked_data["correct_answer"] == "4"
    assert checked_data["explanation"] == "Add the two numbers together."

    submitted = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/submit",
        headers=headers,
        json={"answers": {str(question_id): "4"}, "time_spent_seconds": 25},
    )
    assert submitted.status_code == 200
    result = submitted.json()["data"]
    assert result["score_percent"] == 100
    assert result["is_passed"] is True
    assert result["review"][0]["correct_answer"] == "4"
    assert result["review"][0]["explanation"] == "Add the two numbers together."

    results = client.get("/api/v1/exams/results", headers=headers)
    assert results.status_code == 200
    assert results.json()["data"]["items"][0]["id"] == attempt_id

    other_headers = {"Authorization": f"Bearer {_register_and_login(client)}"}
    private_result = client.get(
        f"/api/v1/exams/attempts/{attempt_id}/result",
        headers=other_headers,
    )
    assert private_result.status_code == 404

    repeated_submission = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/submit",
        headers=headers,
        json={"answers": {str(question_id): "4"}},
    )
    assert repeated_submission.status_code == 409


def test_exam_and_tutor_endpoints_require_authentication(client: TestClient) -> None:
    assert client.get("/api/v1/exams").status_code == 401
    assert client.get("/api/v1/ai/tutor/history").status_code == 401


def test_tutor_chat_and_history_are_available_to_authenticated_student(client: TestClient) -> None:
    token = _register_and_login(client)
    headers = {"Authorization": f"Bearer {token}"}
    ai_tutor.clear_conversation_history()

    response = client.post(
        "/api/v1/ai/tutor/chat",
        headers=headers,
        json={"message": "Can you explain fractions?"},
    )
    assert response.status_code == 200
    assert response.json()["data"]["response"]

    history = client.get("/api/v1/ai/tutor/history", headers=headers)
    assert history.status_code == 200
    assert history.json()["data"]["total"] == 2

    cleared = client.delete("/api/v1/ai/tutor/history", headers=headers)
    assert cleared.status_code == 200
    assert client.get("/api/v1/ai/tutor/history", headers=headers).json()["data"]["total"] == 0


def test_ai_tutor_curriculum_followups_amharic_and_quiz_generation(client: TestClient) -> None:
    """Verify curriculum grounding, follow-ups, Amharic handling, status, and practice quiz generation."""
    token = _register_and_login(client)
    headers = {"Authorization": f"Bearer {token}"}
    ai_tutor.clear_conversation_history()

    status_res = client.get("/api/v1/ai/status", headers=headers)
    assert status_res.status_code == 200
    assert "Grade 12" in status_res.json()["data"]["supported_grades"]

    # Ask an Economics question (matches Grade 12 Economics Unit 2)
    reply1 = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={
            "message": "How do Keynesian multipliers work?",
            "subject": "Economics",
            "grade_level": "Grade 12",
            "language": "en",
        },
    )
    assert reply1.status_code == 200
    data1 = reply1.json()["data"]
    assert "MPC" in data1["response"] or "Multiplier" in data1["response"]
    assert len(data1["next_suggestions"]) >= 2

    # Follow up asking for a worked step-by-step example using conversation history
    reply2 = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={
            "message": "Show a worked step-by-step example",
            "subject": "Economics",
            "grade_level": "Grade 12",
            "language": "en",
        },
    )
    assert reply2.status_code == 200
    assert "Worked" in reply2.json()["data"]["response"] or "MPC" in reply2.json()["data"]["response"]

    # Amharic query auto-detects Amharic language
    reply3 = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={"message": "የአማርኛ ሰዋስው መዋቅር ምንድን ነው?", "subject": "General", "grade_level": "Grade 10"},
    )
    assert reply3.status_code == 200
    assert reply3.json()["data"]["language"] == "am"

    # Generate practice quiz questions for Quiz Me
    quiz_res = client.post(
        "/api/v1/ai/generate-questions",
        headers=headers,
        json={"topic": "Physics", "subject": "Physics", "grade_level": "Grade 10", "count": 3},
    )
    assert quiz_res.status_code == 200
    qs = quiz_res.json()["data"]["questions"]
    assert len(qs) == 3
    assert all("options" in q and q["correct_answer"] in {"a", "b", "c", "d"} for q in qs)


def test_free_course_exam_is_immediately_startable_and_resumable(client: TestClient) -> None:
    """Published free-course exams must be startable from the Exams catalog and resume cleanly."""
    from models.course import Course

    headers = {"Authorization": f"Bearer {_register_and_login(client)}"}
    db, db_gen = _get_test_db()
    try:
        course = Course(
            title=f"Grade 12 Agriculture Practice ({uuid.uuid4().hex[:6]})",
            slug=f"g12-agri-{uuid.uuid4().hex[:6]}",
            subject="Agriculture",
            grade_level="Grade 12",
            is_published=True,
            is_free=True,
            status="published",
        )
        db.add(course)
        db.flush()
        quiz = Quiz(
            course_id=course.id,
            title="Grade 12 Agriculture Unit Assessment",
            slug=f"g12-agri-q-{uuid.uuid4().hex[:6]}",
            subject="Agriculture",
            grade_level="Grade 12",
            is_published=True,
            max_attempts=20,
        )
        db.add(quiz)
        db.flush()
        db.add(
            Question(
                quiz_id=quiz.id,
                question_type="multiple_choice",
                question_text="Why are avocado trees grafted?",
                options=[
                    {"id": "a", "text": "Faster fruiting and uniform quality"},
                    {"id": "b", "text": "Delayed fruiting"},
                ],
                correct_answer="a",
                marks=1,
                display_order=1,
            )
        )
        db.commit()
        qid = quiz.id
    finally:
        db_gen.close()

    # Student NOT yet enrolled can still access & start free course exam
    start1 = client.post(f"/api/v1/exams/{qid}/attempts", headers=headers, json={})
    assert start1.status_code == 201
    attempt_id_1 = start1.json()["data"]["id"]

    # Re-entering Start resumes active in_progress attempt cleanly instead of deadlocking with 409
    start2 = client.post(f"/api/v1/exams/{qid}/attempts", headers=headers, json={})
    assert start2.status_code == 201
    assert start2.json()["data"]["id"] == attempt_id_1
