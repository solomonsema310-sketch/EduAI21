from __future__ import annotations

import uuid

from fastapi.testclient import TestClient

from database.connection import get_db
from main import app
from models.course import Course, Lesson
from models.quiz import Question, Quiz


def _get_test_db():
    db_gen = app.dependency_overrides[get_db]()
    return next(db_gen), db_gen


def test_api_health_and_database_connection(client: TestClient) -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["database"] == "Connect DB!"
    assert body["database_status"] == "ok"


def test_portal_auth_exam_60q_submit_notes_and_ai_flow(client: TestClient) -> None:
    # Seed a full 60-question subject exam + course notes into the isolated test DB
    db, db_gen = _get_test_db()
    unique_tag = uuid.uuid4().hex[:8]
    subject_name = "Physics"
    try:
        course = Course(
            title=f"Grade 12 Physics Mastery {unique_tag}",
            slug=f"physics-mastery-{unique_tag}",
            subject=subject_name,
            grade_level="Grade 12",
            short_description="Kinematics, forces, and energy.",
            description="Complete Ethiopian Grade 12 Physics guide.",
            is_published=True,
            is_free=True,
            total_lessons=1,
            status="published",
        )
        db.add(course)
        db.flush()
        db.add(
            Lesson(
                course_id=course.id,
                title="Newtonian Mechanics",
                slug=f"mechanics-{unique_tag}",
                content_text="F = m * a connects net force, mass, and acceleration.",
                lesson_order=1,
                duration_minutes=40,
                is_published=True,
            )
        )
        quiz = Quiz(
            title=f"Physics 60Q Model Exam {unique_tag}",
            slug=f"physics-60q-{unique_tag}",
            subject=subject_name,
            grade_level="Grade 12",
            difficulty="hard",
            time_limit_minutes=90,
            passing_score_percent=60.0,
            max_attempts=10,
            show_correct_answers=True,
            show_explanations=True,
            is_published=True,
        )
        db.add(quiz)
        db.flush()
        question_ids: list[int] = []
        for idx in range(1, 61):
            q = Question(
                quiz_id=quiz.id,
                question_type="multiple_choice",
                subject=subject_name,
                grade_level="Grade 12",
                difficulty="medium",
                question_text=f"[{unique_tag}] Physics Question #{idx}: What is 2 * {idx}?",
                options=[
                    {"id": "a", "value": "a", "text": str(2 * idx - 1), "label": str(2 * idx - 1)},
                    {"id": "b", "value": "b", "text": str(2 * idx), "label": str(2 * idx)},
                    {"id": "c", "value": "c", "text": str(2 * idx + 1), "label": str(2 * idx + 1)},
                    {"id": "d", "value": "d", "text": str(2 * idx + 2), "label": str(2 * idx + 2)},
                ],
                correct_answer="b",
                explanation=f"2 multiplied by {idx} equals {2 * idx}.",
                marks=1.0,
                display_order=idx,
                is_active=True,
            )
            db.add(q)
            db.flush()
            question_ids.append(q.id)
        db.commit()
    finally:
        db_gen.close()

    # 1. Signup & Login
    email = f"scholar-{unique_tag}@eduai.et"
    password = "StrongPassword123!"
    signup = client.post(
        "/api/auth/signup",
        json={
            "full_name": "Dawit Bekele",
            "email": email,
            "password": password,
            "grade_level": "Grade 12",
        },
    )
    assert signup.status_code == 201
    signup_data = signup.json()["data"]
    assert signup_data["access_token"]
    assert signup_data["user"]["email"] == email

    login = client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    assert login.status_code == 200
    token = login.json()["data"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Subjects summary
    subjects_res = client.get("/api/subjects")
    assert subjects_res.status_code == 200
    subj_items = subjects_res.json()["data"]["items"]
    physics_entry = next(item for item in subj_items if item["subject"] == "Physics")
    assert physics_entry["has_60_question_exam"] is True

    # 3. Fetch randomized 60-question exam (must NOT leak answer keys)
    exam_res = client.get("/api/exams/Physics", headers=headers)
    assert exam_res.status_code == 200
    exam_data = exam_res.json()["data"]
    assert exam_data["total_questions"] == 60
    assert len(exam_data["questions"]) == 60
    for q in exam_data["questions"]:
        assert "correct_answer" not in q
        assert "explanation" not in q
        assert all("is_correct" not in o for o in q["options"])

    # 4. Submit answers & verify DB persistence + grading
    answers = {str(q["id"]): "b" for q in exam_data["questions"][:45]}
    answers.update({str(q["id"]): "a" for q in exam_data["questions"][45:]})
    submit_res = client.post(
        "/api/exams/submit",
        headers=headers,
        json={"subject": "Physics", "answers": answers, "time_spent_seconds": 320},
    )
    assert submit_res.status_code == 200
    graded = submit_res.json()["data"]
    assert graded["correct_count"] == 45
    assert graded["incorrect_count"] == 15
    assert graded["percentage"] == 75.0
    assert graded["is_passed"] is True
    assert len(graded["breakdown"]) == 60

    # 5. User-scoped /api/results isolation
    my_results = client.get("/api/results", headers=headers)
    assert my_results.status_code == 200
    assert len(my_results.json()["data"]["items"]) >= 1

    other_signup = client.post(
        "/api/auth/signup",
        json={"full_name": "Other User", "email": f"other-{unique_tag}@eduai.et", "password": password},
    )
    other_headers = {"Authorization": f"Bearer {other_signup.json()['data']['access_token']}"}
    other_results = client.get("/api/results", headers=other_headers)
    assert other_results.status_code == 200
    assert other_results.json()["data"]["total"] == 0

    # 6. AI Explain (by question_id)
    first_qid = exam_data["questions"][0]["id"]
    explain_res = client.post(
        "/api/ai/explain",
        headers=headers,
        json={"question_id": first_qid, "student_answer": "a"},
    )
    assert explain_res.status_code == 200
    assert "explanation" in explain_res.json()["data"]

    # 7. AI Study Plan
    plan_res = client.post(
        "/api/ai/study-plan",
        headers=headers,
        json={"weekly_hours": 14, "target_grade": "Grade 12 EUEE"},
    )
    assert plan_res.status_code == 200
    plan_data = plan_res.json()["data"]
    assert plan_data["exams_analyzed"] >= 1
    assert len(plan_data["recommended_schedule"]) >= 1

    # 8. Study Notes
    notes_res = client.get("/api/notes/Physics")
    assert notes_res.status_code == 200
    assert notes_res.json()["data"]["subject"] == "Physics"
    assert notes_res.json()["data"]["total_units"] >= 1


def test_structured_course_lessons_and_progress_persistence(client: TestClient) -> None:
    """Verify course lessons return structured notes and persist Mark-as-Completed progress."""
    unique_tag = uuid.uuid4().hex[:8]
    db, db_gen = _get_test_db()
    try:
        course = Course(
            title=f"Grade 10 Physics: Thermal & Electricity ({unique_tag})",
            slug=f"g10-phys-{unique_tag}",
            subject="Physics",
            grade_level="Grade 10",
            is_published=True,
            is_free=True,
            total_lessons=2,
            status="published",
        )
        db.add(course)
        db.flush()

        l1 = Lesson(
            course_id=course.id,
            title="Direct Current Circuits and Ohm's Law",
            slug=f"ohm-{unique_tag}",
            content_text="V = IR",
            lesson_order=1,
            is_published=True,
        )
        l2 = Lesson(
            course_id=course.id,
            title="Electrostatics and Coulomb's Law",
            slug=f"coulomb-{unique_tag}",
            content_text="F = kq1q2/r^2",
            lesson_order=2,
            is_published=True,
        )
        db.add_all([l1, l2])
        db.commit()
        course_id, lesson1_id = course.id, l1.id
    finally:
        db_gen.close()

    signup = client.post(
        "/api/auth/signup",
        json={
            "full_name": "Meron Tadesse",
            "email": f"meron-{unique_tag}@eduai.et",
            "password": "StrongPassword123!",
            "grade_level": "Grade 10",
        },
    )
    assert signup.status_code == 201
    token = signup.json()["data"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Enroll, read structured notes, mark completed, and verify persisted progress
    enroll = client.post(f"/api/v1/courses/{course_id}/enroll", headers=headers, json={})
    assert enroll.status_code == 200

    mark = client.post(
        f"/api/v1/courses/{course_id}/progress",
        headers=headers,
        json={"lesson_id": lesson1_id, "completed": True, "minutes_spent": 25},
    )
    assert mark.status_code == 200

    lessons_res = client.get(f"/api/v1/courses/{course_id}/lessons", headers=headers)
    assert lessons_res.status_code == 200
    ldata = lessons_res.json()["data"]
    assert ldata["total"] == 2
    assert ldata["completed_lesson_ids"] == [lesson1_id]
    first_lesson = ldata["items"][0]
    assert first_lesson["is_completed"] is True
    notes = first_lesson["structured_notes"]
    assert notes["overview"]
    assert len(notes["key_concepts"]) >= 1
    assert len(notes["formulas_or_rules"]) >= 1
    assert len(notes["examples"]) >= 1
    assert len(notes["takeaways"]) >= 1

    prog_res = client.get(f"/api/v1/courses/{course_id}/progress", headers=headers)
    assert prog_res.status_code == 200
    pdata = prog_res.json()["data"]
    assert pdata["enrolled"] is True
    assert pdata["completed_lessons_count"] == 1
    assert pdata["progress_percent"] == 50.0


def test_full_moe_curriculum_catalog_structure_and_filtering(client: TestClient) -> None:
    """Verify Grades 8–12 MoE curriculum chapters contain complete 5-part structured notes and filter cleanly."""
    from curriculum_chapters import get_all_full_curriculum_courses

    catalog = get_all_full_curriculum_courses()
    expected_counts = {
        "Grade 8": 6,
        "Grade 9": 10,
        "Grade 10": 10,
        "Grade 11": 11,
        "Grade 12": 11,
    }
    by_grade: dict[str, list[dict]] = {}
    for entry in catalog:
        by_grade.setdefault(entry["grade_level"], []).append(entry)
        assert len(entry["chapters"]) >= 5
        for ch in entry["chapters"]:
            sn = ch["structured_notes"]
            assert len(sn["learning_objectives"]) >= 1
            assert sn["overview"]
            assert len(sn["key_concepts"]) >= 1
            assert len(sn["definitions"]) >= 1
            assert len(sn["formulas_or_rules"]) >= 1
            assert len(sn["examples"]) >= 1
            assert sn["summary"]
            assert len(sn["exam_tips"]) >= 1

    for grade, count in expected_counts.items():
        assert len(by_grade[grade]) == count

    # Verify Agriculture course & /api/v1/courses grade/subject filtering + /api/notes/Agriculture
    sample_g12_ag = next(
        c for c in catalog if c["grade_level"] == "Grade 12" and c["subject"] == "Agriculture"
    )
    db, db_gen = _get_test_db()
    try:
        course = Course(
            title=sample_g12_ag["title"],
            slug=f"{sample_g12_ag['slug']}-{uuid.uuid4().hex[:6]}",
            subject="Agriculture",
            grade_level="Grade 12",
            is_published=True,
            is_free=True,
            total_lessons=len(sample_g12_ag["chapters"]),
            status="published",
        )
        db.add(course)
        db.flush()
        first_ch = sample_g12_ag["chapters"][0]
        lesson = Lesson(
            course_id=course.id,
            title=first_ch["title"],
            slug=f"{first_ch['slug']}-{uuid.uuid4().hex[:6]}",
            content_text=first_ch["content_text"],
            lesson_order=1,
            section="Unit 1",
            is_published=True,
            learning_objectives=first_ch["structured_notes"]["learning_objectives"],
            additional_metadata={"structured_notes": first_ch["structured_notes"]},
        )
        db.add(lesson)
        db.commit()
        cid = course.id
    finally:
        db_gen.close()

    filtered = client.get("/api/v1/courses?grade_level=Grade+12&subject=Agriculture&page_size=100")
    assert filtered.status_code == 200
    items = filtered.json()["data"]["items"]
    assert any(item["id"] == cid for item in items)

    notes_ag = client.get("/api/notes/Agriculture")
    assert notes_ag.status_code == 200
    assert notes_ag.json()["data"]["subject"] == "Agriculture"
    assert notes_ag.json()["data"]["total_units"] >= 1
    matching_unit = next(u for u in notes_ag.json()["data"]["units"] if u["course_id"] == cid)
    assert len(matching_unit["lessons"][0]["structured_notes"]["learning_objectives"]) >= 1
