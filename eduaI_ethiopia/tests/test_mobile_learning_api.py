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


def test_ai_curriculum_solver_handles_math_physics_and_exam_qa(client: TestClient) -> None:
    headers = {"Authorization": f"Bearer {_register_and_login(client)}"}

    linear = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={"message": "Solve 3x - 7 = 14", "subject": "Mathematics", "grade_level": "Grade 10"},
    )
    assert linear.status_code == 200
    assert "7" in linear.json()["data"]["response"]

    quad = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={"message": "Solve x^2 - 5x + 6 = 0", "subject": "Mathematics", "grade_level": "Grade 10"},
    )
    assert quad.status_code == 200
    quad_text = quad.json()["data"]["response"]
    assert "3" in quad_text and "2" in quad_text

    physics = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={"message": "Calculate force when m = 5 kg and a = 4 m/s^2", "subject": "Physics", "grade_level": "Grade 10"},
    )
    assert physics.status_code == 200
    assert "20 N" in physics.json()["data"]["response"]

    qa = client.post(
        "/api/v1/ai/tutor",
        headers=headers,
        json={
            "message": 'Explain why the answer to "Which phylum do insects, spiders, and crustaceans belong to?" is (C)',
            "subject": "Biology",
            "grade_level": "Grade 12",
        },
    )
    assert qa.status_code == 200
    assert "Arthropoda" in qa.json()["data"]["response"]


def test_single_question_exam_flag_review_and_explanation(client: TestClient) -> None:
    """Verify single-question serving, flag persistence, immediate check, and review explanations."""
    headers = {"Authorization": f"Bearer {_register_and_login(client)}"}
    db, db_gen = _get_test_db()
    try:
        quiz = Quiz(
            title="Grade 11 Physics Single Question Exam",
            slug=f"g11-phys-{uuid.uuid4().hex[:6]}",
            subject="Physics",
            grade_level="Grade 11",
            is_published=True,
            show_correct_answers=True,
            show_explanations=True,
            max_attempts=5,
        )
        db.add(quiz)
        db.flush()
        q1 = Question(
            quiz_id=quiz.id,
            question_type="multiple_choice",
            question_text="What is the SI unit of force?",
            options=[
                {"id": "A", "value": "A", "text": "Newton", "label": "Newton"},
                {"id": "B", "value": "B", "text": "Joule", "label": "Joule"},
            ],
            correct_answer="A",
            explanation="Force equals mass times acceleration, measured in Newtons (kg*m/s^2).",
            marks=1.0,
            display_order=1,
        )
        q2 = Question(
            quiz_id=quiz.id,
            question_type="multiple_choice",
            question_text="Which quantity is a scalar?",
            options=[
                {"id": "A", "value": "A", "text": "Velocity", "label": "Velocity"},
                {"id": "B", "value": "B", "text": "Speed", "label": "Speed"},
            ],
            correct_answer="B",
            explanation="Speed has magnitude only and no direction, making it a scalar quantity.",
            marks=1.0,
            display_order=2,
        )
        db.add(q1)
        db.add(q2)
        db.commit()
        qid = quiz.id
        q1_id = q1.id
        q2_id = q2.id
    finally:
        db_gen.close()

    start = client.post(f"/api/v1/exams/{qid}/attempts", headers=headers, json={})
    assert start.status_code == 201
    attempt_id = start.json()["data"]["id"]
    assert start.json()["data"]["flagged_question_ids"] == []
    assert "correct_answer" not in start.json()["data"]["questions"][0]

    # Single-question view endpoint (question 1 -> Next -> question 2)
    single_1 = client.get(f"/api/v1/exams/attempts/{attempt_id}/question/1", headers=headers)
    assert single_1.status_code == 200
    d1 = single_1.json()["data"]
    assert d1["question_number"] == 1
    assert d1["total_questions"] == 2
    assert d1["has_previous"] is False
    assert d1["has_next"] is True
    assert d1["question"]["id"] == q1_id
    assert "correct_answer" not in d1["question"]

    # Flag question 2 for review
    flag_res = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/questions/{q2_id}/flag",
        headers=headers,
        json={"flagged": True},
    )
    assert flag_res.status_code == 200
    assert flag_res.json()["data"]["is_flagged"] is True
    assert flag_res.json()["data"]["flagged_question_ids"] == [q2_id]

    single_2 = client.get(f"/api/v1/exams/attempts/{attempt_id}/question/2", headers=headers)
    assert single_2.status_code == 200
    d2 = single_2.json()["data"]
    assert d2["question"]["id"] == q2_id
    assert d2["is_flagged"] is True
    assert d2["has_previous"] is True
    assert d2["has_next"] is False

    # Immediate check-question returns correctness & explanation
    check_res = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/check-question",
        headers=headers,
        json={"question_id": q1_id, "answer": "A"},
    )
    assert check_res.status_code == 200
    assert check_res.json()["data"]["is_correct"] is True
    assert "Newtons" in check_res.json()["data"]["explanation"]

    # Resume attempt retains flagged_question_ids
    resumed = client.post(f"/api/v1/exams/{qid}/attempts", headers=headers, json={})
    assert resumed.status_code == 201
    assert resumed.json()["data"]["flagged_question_ids"] == [q2_id]

    # Submit attempt and inspect review explanations + flag state
    submit_res = client.post(
        f"/api/v1/exams/attempts/{attempt_id}/submit",
        headers=headers,
        json={"answers": {str(q1_id): "A", str(q2_id): "A"}, "time_spent_seconds": 45},
    )
    assert submit_res.status_code == 200
    review = submit_res.json()["data"]["review"]
    assert len(review) == 2
    assert review[0]["is_flagged"] is False
    assert "Newtons" in review[0]["explanation"]
    assert review[1]["is_flagged"] is True
    assert review[1]["is_correct"] is False
    assert review[1]["correct_answer"] == "B"
    assert "scalar" in review[1]["explanation"]


def test_tmp_upload_and_document_mcq_generation(client: TestClient, monkeypatch) -> None:
    """Verify uploads use /tmp storage, clean up temporary files, and generate MCQs with explanations."""
    import os
    import sys
    import tempfile
    import types
    from config.settings import settings
    from services.content_service import content_service

    assert tempfile.gettempdir().lower() in settings.UPLOAD_DIR.lower()

    temp_path = content_service.save_temp_upload("sample notes.pdf", b"%PDF-1.4 sample payload")
    try:
        assert os.path.exists(temp_path)
        assert os.path.dirname(temp_path) == os.path.normpath(settings.UPLOAD_DIR)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

    # Stub pypdf so extract_document_text runs the /tmp write -> parse -> cleanup path deterministically
    fake_page = types.SimpleNamespace(
        extract_text=lambda: (
            "Photosynthesis converts light energy into chemical energy inside chloroplasts. "
            "Chlorophyll absorbs red and blue wavelengths of light efficiently. "
            "Stomata regulate gas exchange of carbon dioxide and oxygen in leaves. "
            "The Calvin cycle fixes carbon dioxide into glucose in the stroma."
        )
    )
    fake_pypdf = types.SimpleNamespace(PdfReader=lambda _path: types.SimpleNamespace(pages=[fake_page]))
    monkeypatch.setitem(sys.modules, "pypdf", fake_pypdf)

    before_files = set(os.listdir(settings.UPLOAD_DIR)) if os.path.isdir(settings.UPLOAD_DIR) else set()
    headers = {"Authorization": f"Bearer {_register_and_login(client)}"}
    res = client.post(
        "/api/v1/exams/generate-from-file",
        headers=headers,
        files={"file": ("biology_unit1.pdf", b"%PDF-1.4 fake bytes", "application/pdf")},
        data={"title": "Biology Unit 1 Exam", "subject": "Biology", "grade_level": "Grade 11", "count": "3", "difficulty": "medium"},
    )
    assert res.status_code == 201, res.text
    payload = res.json()["data"]
    assert payload["questions_generated"] == 3
    assert payload["source_text_chars"] > 50

    after_files = set(os.listdir(settings.UPLOAD_DIR)) if os.path.isdir(settings.UPLOAD_DIR) else set()
    assert after_files == before_files

    exam_detail = client.get(f"/api/v1/exams/{payload['id']}", headers=headers)
    assert exam_detail.status_code == 200
    assert len(exam_detail.json()["data"]["questions"]) == 3


def test_google_auth_config_and_account_creation(client: TestClient, monkeypatch) -> None:
    """Verify Google OAuth config endpoint and student account creation/login via verified claims."""
    from config.settings import settings
    from services.auth_service import AuthService

    monkeypatch.setattr(settings, "GOOGLE_CLIENT_ID", "test-google-client.apps.googleusercontent.com")
    cfg = client.get("/api/v1/auth/google/config")
    assert cfg.status_code == 200
    assert cfg.json()["data"] == {
        "configured": True,
        "client_id": "test-google-client.apps.googleusercontent.com",
    }

    email = f"google.student.{uuid.uuid4().hex[:6]}@gmail.com"
    monkeypatch.setattr(
        AuthService,
        "_verify_google_id_token",
        staticmethod(
            lambda cred, cid: {
                "email": email,
                "email_verified": "true",
                "name": "Solomon Sema",
                "given_name": "Solomon",
                "family_name": "Sema",
                "picture": "https://example.com/avatar.png",
            }
        ),
    )

    first = client.post("/api/v1/auth/google", json={"credential": "fake-jwt-token"})
    assert first.status_code == 200, first.text
    d1 = first.json()["data"]
    assert d1["access_token"]
    assert d1["user"]["email"] == email
    assert d1["user"]["full_name"] == "Solomon Sema"
    assert d1["user"]["is_verified"] is True

    # Second login with same Google email signs into the same account
    second = client.post("/api/v1/auth/google", json={"credential": "fake-jwt-token"})
    assert second.status_code == 200
    assert second.json()["data"]["user"]["id"] == d1["user"]["id"]


def test_demo_student_auto_provisions_and_authenticates(client: TestClient) -> None:
    """Demo student login works out-of-the-box on a fresh DB while rejecting bad passwords."""
    bad = client.post(
        "/api/v1/auth/login",
        json={"email": "teststudent@eduai.et", "password": "WrongPassword1!"},
    )
    assert bad.status_code == 401

    ok = client.post(
        "/api/v1/auth/login",
        json={"email": "teststudent@eduai.et", "password": "Password123!"},
    )
    assert ok.status_code == 200, ok.text
    payload = ok.json()["data"]
    assert payload["access_token"]
    assert payload["user"]["email"] == "teststudent@eduai.et"
    assert payload["user"]["role"] == "student"


def test_brightmind21_tutor_answers_broad_stem_humanities_and_amharic(client: TestClient) -> None:
    """Verify AI BrightMind21 solves percentages, stats, geometry, chemistry, and core K-12 subjects."""
    headers = {"Authorization": f"Bearer {_register_and_login(client)}"}

    pct = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "What is 20% of 450?"})
    assert pct.status_code == 200
    assert "90" in pct.json()["data"]["response"]

    stats = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "Find mean and median of 4, 8, 12, 16"})
    assert stats.status_code == 200
    assert "10" in stats.json()["data"]["response"]

    chem = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "Calculate molarity when n=2 moles and V=0.5"})
    assert chem.status_code == 200
    assert "4" in chem.json()["data"]["response"]

    bio = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "Explain mitosis vs meiosis", "subject": "Biology"})
    assert bio.status_code == 200
    assert "diploid" in bio.json()["data"]["response"].lower()

    it_q = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "Explain SQL WHERE vs HAVING", "subject": "Information Technology"})
    assert it_q.status_code == 200
    assert "GROUP BY" in it_q.json()["data"]["response"]

    am_q = client.post("/api/v1/ai/tutor", headers=headers, json={"message": "What is DNA replication?", "language": "am"})
    assert am_q.status_code == 200
    assert "የአማርኛ" in am_q.json()["data"]["response"]
    assert "DNA" in am_q.json()["data"]["response"]
