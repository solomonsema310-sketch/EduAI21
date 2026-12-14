from types import SimpleNamespace
from unittest.mock import MagicMock, Mock

import bcrypt
from ai.analytics import LearningAnalytics
from ai.question_generator import QuestionGenerator
from ai.tutor import AITutor
from database.repositories import BaseRepository, UserRepository
from models.course import Course
from models.payment import Payment
from services.auth_service import (
    AuthService,
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_password,
)
from services.course_service import CourseService
from services.exam_service import ExamService
from services.user_service import UserService
from utils.constants import DIFFICULTY_EXPERT, STATUS_PUBLISHED
from utils.helpers import mask_email, mask_phone
from utils.validators import validate_phone


def test_base_repository_accepts_model_class() -> None:
    repository = BaseRepository(Course)

    assert repository.model is Course


def test_user_repository_uses_its_declared_model() -> None:
    repository = UserRepository()

    assert repository.model.__name__ == "User"


def test_payment_metadata_column_does_not_shadow_sqlalchemy_metadata() -> None:
    assert Payment.__table__.c["metadata"].name == "metadata"
    assert Payment.raw_metadata.property.columns[0].name == "metadata"


def test_published_and_expert_constants_are_available() -> None:
    assert STATUS_PUBLISHED == "published"
    assert DIFFICULTY_EXPERT == "expert"


def test_authentication_uses_username_for_non_email_identifier() -> None:
    service = AuthService()
    username_lookup = Mock(return_value=None)
    service.user_repo.get_by_username = username_lookup
    service.user_repo.get_by_email = Mock(return_value=None)

    user = service.authenticate_user(None, "student01", "password")

    assert user is None
    username_lookup.assert_called_once_with(None, "student01")


def test_password_verifier_accepts_legacy_bcrypt_hashes() -> None:
    password = "LegacyPass123!"
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    assert verify_password(password, hashed)
    assert not verify_password("wrong-password", hashed)


def test_access_and_refresh_tokens_decode_their_payloads() -> None:
    payload = {"sub": "123", "role": "student"}
    access_token, _ = create_access_token(payload)
    refresh_token, _ = create_refresh_token(payload)

    assert decode_token(access_token)["type"] == "access"
    assert decode_token(refresh_token)["type"] == "refresh"


def test_course_slug_appends_counter_when_base_slug_exists() -> None:
    service = CourseService()
    service.course_repo.get_by_field = Mock(
        side_effect=[SimpleNamespace(id=1), None],
    )

    assert service.generate_unique_slug(None, "Course Name") == "course-name-2"


def test_exam_service_grades_essay_word_overlap() -> None:
    question = SimpleNamespace(
        question_type="essay",
        correct_answer="photosynthesis converts sunlight into chemical energy",
    )

    assert ExamService().is_answer_correct(
        question,
        "Photosynthesis converts sunlight into chemical energy in plants.",
    )


def test_tutor_tracks_conversation_and_grades_answer() -> None:
    tutor = AITutor()
    response = tutor.generate_response(
        student_id=12,
        message="How does photosynthesis work?",
    )
    grade = tutor.grade_answer(
        question_id=1,
        student_answer="B",
        question_type="multiple_choice",
        correct_answer="B",
    )

    assert response["response"]
    assert len(tutor.get_conversation_history(12)) == 2
    assert grade["is_correct"]


def test_question_generator_supports_question_and_quiz_shapes() -> None:
    generator = QuestionGenerator()
    questions = generator.generate_questions(
        topic="fractions",
        count=3,
        difficulty="easy",
    )
    quiz = generator.generate_quiz(
        topic="fractions",
        num_questions=2,
        difficulty="easy",
    )

    assert len(questions) == 3
    assert all(question["question_text"] for question in questions)
    assert quiz["total_questions"] == 2
    assert len(quiz["questions"]) == 2


def test_analytics_empty_results_include_required_keys() -> None:
    analytics = LearningAnalytics()
    progress = analytics.calculate_progress(student_id=12)
    engagement = analytics.calculate_engagement(student_id=12)
    report = analytics.generate_student_report(student_id=12)

    assert progress["overall_percent"] == 0
    assert "level" in engagement
    assert "overall_summary" in report


def test_course_analytics_handles_mocked_numeric_values() -> None:
    analytics = LearningAnalytics()

    result = analytics.generate_course_analytics(
        course_id=3,
        enrollments=[SimpleNamespace(progress_percent=MagicMock())],
        grades=[MagicMock()],
    )

    assert result["total_students_enrolled"] == 1
    assert 0 <= result["average_progress_percent"] <= 100
    assert 0 <= result["average_quiz_score"] <= 100


def test_user_profile_ignores_unsafe_fields() -> None:
    service = UserService()
    user = SimpleNamespace(id=12, full_name="Student")
    service.user_repo.get_by_id = Mock(return_value=user)
    service.user_repo.update = Mock(side_effect=lambda db, current, values: values)

    update = service.update_profile(
        None,
        12,
        {"full_name": "Updated Student", "role": "system_admin", "password_hash": "bad"},
    )

    assert update["full_name"] == "Updated Student"
    assert "role" not in update
    assert "password_hash" not in update


def test_masking_and_ethiopian_phone_validation() -> None:
    assert mask_email("test@example.com") == "te**@e******.***"
    assert mask_phone("+251911234567") == "+25191******67"
    assert validate_phone("+251911234567") == "+251911234567"
