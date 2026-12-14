from unittest.mock import MagicMock
import pytest

from actors.base_actor import BaseActor
from actors.actor_factory import (
    get_actor,
    get_actor_for_user,
    get_all_roles,
    get_role_display_name,
    get_role_category,
)
from actors.user_actors.student import StudentActor
from actors.user_actors.teacher import TeacherActor
from actors.user_actors.parent import ParentActor
from actors.user_actors.guest import GuestActor
from actors.user_actors.school_admin import SchoolAdminActor
from actors.user_actors.content_creator import ContentCreatorActor
from actors.admin_actors.system_admin import SystemAdminActor
from actors.admin_actors.content_admin import ContentAdminActor
from actors.admin_actors.education_admin import EducationAdminActor
from actors.admin_actors.finance_admin import FinanceAdminActor
from actors.admin_actors.support_admin import SupportAdminActor
from models.user import User


class DummyActor(BaseActor):
    role = "guest"
    role_name = "Guest"
    permissions = {"read_public"}

    def get_dashboard_data(self, db):
        return {}


class TestBaseActor:
    def test_base_actor_default_permissions(self):
        actor = DummyActor()
        assert isinstance(actor.permissions, set)
        assert actor.has_permission("unknown_perm") is False

    def test_base_actor_has_permission(self):
        actor = DummyActor()
        assert actor.has_permission("read_public") is True
        assert actor.has_permission("forbidden") is False

    def test_base_actor_can_access_admin_panel(self):
        actor = DummyActor()
        assert actor.can_access_admin_panel() is False

    def test_base_actor_to_dict(self):
        actor = DummyActor()
        d = actor.to_dict()
        assert d["role"] is None
        assert "permissions" in d
        assert "allowed_actions" in d


class TestStudentActor:
    def test_student_actor_created(self):
        user = MagicMock(spec=User, is_active=True, role="student")
        actor = StudentActor(user=user)
        assert actor.is_authenticated is True
        assert actor.role == "student"

    def test_student_actor_permissions(self):
        actor = StudentActor()
        perms = actor.permissions
        assert "view_own_profile" in perms
        assert "enroll_courses" in perms

    def test_student_cannot_access_admin(self):
        user = MagicMock(spec=User, is_active=True, role="student")
        actor = StudentActor(user=user)
        assert actor.can_access_admin_panel() is False

    def test_student_can_enroll(self):
        actor = StudentActor()
        assert actor.can_enroll() is True

    def test_student_can_view_own_grades(self):
        actor = StudentActor()
        assert actor.can_view_own_grades() is True


class TestTeacherActor:
    def test_teacher_actor_created(self):
        user = MagicMock(spec=User, is_active=True, role="teacher")
        actor = TeacherActor(user=user)
        assert actor.is_authenticated is True
        assert actor.role == "teacher"

    def test_teacher_permissions(self):
        actor = TeacherActor()
        perms = actor.permissions
        assert "create_course" in perms

    def test_teacher_can_create_course(self):
        actor = TeacherActor()
        assert actor.can_create_course() is True


class TestParentActor:
    def test_parent_actor_created(self):
        user = MagicMock(spec=User, is_active=True, role="parent")
        actor = ParentActor(user=user)
        assert actor.is_authenticated is True
        assert actor.role == "parent"

    def test_parent_permissions(self):
        actor = ParentActor()
        perms = actor.permissions
        assert "view_child_progress" in perms


class TestContentCreatorActor:
    def test_content_creator_actor_created(self):
        user = MagicMock(spec=User, is_active=True, role="content_creator")
        actor = ContentCreatorActor(user=user)
        assert actor.is_authenticated is True
        assert actor.role == "content_creator"

    def test_content_creator_permissions(self):
        actor = ContentCreatorActor()
        assert "create_content" in actor.permissions or actor.has_permission("create_content") is True


class TestSchoolAdminActor:
    def test_school_admin_can_access_admin(self):
        user = MagicMock(spec=User, is_active=True, role="school_admin")
        actor = SchoolAdminActor(user=user)
        assert actor.can_access_admin_panel() is True

    def test_school_admin_permissions(self):
        actor = SchoolAdminActor()
        perms = actor.permissions
        assert "manage_school" in perms


class TestGuestActor:
    def test_guest_actor_not_authenticated(self):
        actor = GuestActor()
        assert actor.is_authenticated is False

    def test_guest_can_browse(self):
        actor = GuestActor()
        assert actor.has_permission("browse") is True

    def test_guest_cannot_enroll(self):
        actor = GuestActor()
        assert actor.can_enroll() is False


class TestSystemAdminActor:
    def test_system_admin_all_permissions(self):
        actor = SystemAdminActor()
        perms = actor.permissions
        assert "view_users" in perms
        assert actor.has_permission("arbitrary_perm") is True

    def test_system_admin_can_access_admin(self):
        user = MagicMock(spec=User, is_active=True, role="system_admin")
        actor = SystemAdminActor(user=user)
        assert actor.can_access_admin_panel() is True

    def test_system_admin_can_manage_roles(self):
        actor = SystemAdminActor()
        assert actor.can_manage_roles() is True


class TestContentAdminActor:
    def test_content_admin_approval_permissions(self):
        actor = ContentAdminActor()
        assert actor.has_permission("approve_courses") is True


class TestEducationAdminActor:
    def test_education_admin_analytics(self):
        user = MagicMock(spec=User, is_active=True, role="education_admin")
        actor = EducationAdminActor(user=user)
        assert actor.can_view_analytics() is True


class TestFinanceAdminActor:
    def test_finance_admin_payments(self):
        actor = FinanceAdminActor()
        assert actor.has_permission("process_refund") is True


class TestSupportAdminActor:
    def test_support_admin_tickets(self):
        actor = SupportAdminActor()
        assert actor.has_permission("reset_user_password") is True


class TestActorFactory:
    def test_get_actor_for_student(self):
        user = MagicMock(spec=User, role="student")
        actor = get_actor_for_user(user)
        assert isinstance(actor, StudentActor)

    def test_get_actor_for_teacher(self):
        user = MagicMock(spec=User, role="teacher")
        actor = get_actor_for_user(user)
        assert isinstance(actor, TeacherActor)

    def test_get_actor_for_guest(self):
        actor = get_actor_for_user(None)
        assert isinstance(actor, GuestActor)

    def test_get_actor_for_system_admin(self):
        user = MagicMock(spec=User, role="system_admin")
        actor = get_actor_for_user(user)
        assert isinstance(actor, SystemAdminActor)

    def test_get_all_roles(self):
        roles = get_all_roles()
        assert "student" in roles
        assert "teacher" in roles
        assert "system_admin" in roles

    def test_get_role_display_name(self):
        assert get_role_display_name("student") == "Student"
        assert get_role_display_name("teacher") == "Teacher"

    def test_get_role_category(self):
        assert get_role_category("student") == "user"
        assert get_role_category("system_admin") == "admin"
        assert get_role_category("guest") == "guest"


class TestActorPermissionsCrossRole:
    @pytest.mark.parametrize(
        "role,expected_perm",
        [
            ("student", "view_courses"),
            ("student", "enroll_courses"),
            ("teacher", "create_course"),
            ("teacher", "grade_quizzes"),
            ("parent", "view_child_progress"),
            ("content_creator", "create_content"),
            ("school_admin", "manage_school"),
            ("system_admin", "manage_users"),
            ("finance_admin", "manage_payments"),
            ("support_admin", "manage_support_tickets"),
        ],
    )
    def test_role_has_expected_permission(self, role: str, expected_perm: str):
        actor = get_actor(role)
        assert actor.has_permission(expected_perm), f"{role} should have {expected_perm}"
