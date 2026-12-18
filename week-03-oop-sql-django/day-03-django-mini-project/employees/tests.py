from django.contrib.auth.models import Group, Permission, User
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .models import Department, Employee

MANAGER_PERMS = ["add_department", "view_department", "change_department", "delete_department"]
OPERATOR_PERMS = ["add_employee", "view_employee", "change_employee", "delete_employee"]


def make_user(username, group_name, codenames):
    group, _ = Group.objects.get_or_create(name=group_name)
    group.permissions.set(
        Permission.objects.filter(content_type__app_label="employees", codename__in=codenames)
    )
    user = User.objects.create_user(username=username, password="test-pass-12345")
    user.groups.add(group)
    return user


class AuthPracticalTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.manager = make_user("manager1", "Manager", MANAGER_PERMS)
        cls.operator = make_user("operator1", "Operator", OPERATOR_PERMS)
        cls.department = Department.objects.create(name="IT Lab", description="Test")
        cls.employee = Employee.objects.create(
            name="Ali", email="ali@example.com", designation="Dev",
            salary="50000.00", department=cls.department,
        )

    # Anonymous
    def test_anonymous_redirected_to_login(self):
        for name in ["dashboard", "department_list", "employee_list"]:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 302, name)
            self.assertIn("/login/", response.url)

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)

    # Manager
    def test_manager_can_view_departments(self):
        self.client.force_login(self.manager)
        self.assertEqual(self.client.get(reverse("department_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("department_add")).status_code, 200)

    def test_manager_forbidden_from_employees(self):
        self.client.force_login(self.manager)
        self.assertEqual(self.client.get(reverse("employee_list")).status_code, 403)
        self.assertEqual(self.client.get(reverse("employee_add")).status_code, 403)
        self.assertEqual(
            self.client.get(reverse("employee_edit", args=[self.employee.pk])).status_code, 403
        )

    def test_manager_dashboard_shows_only_department_count(self):
        self.client.force_login(self.manager)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("total_departments", response.context)
        self.assertNotIn("total_employees", response.context)

    # Operator
    def test_operator_can_view_employees(self):
        self.client.force_login(self.operator)
        self.assertEqual(self.client.get(reverse("employee_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("employee_add")).status_code, 200)

    def test_operator_forbidden_from_departments(self):
        self.client.force_login(self.operator)
        self.assertEqual(self.client.get(reverse("department_list")).status_code, 403)
        self.assertEqual(self.client.get(reverse("department_add")).status_code, 403)
        self.assertEqual(
            self.client.get(reverse("department_edit", args=[self.department.pk])).status_code, 403
        )

    def test_operator_dashboard_shows_only_employee_count(self):
        self.client.force_login(self.operator)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("total_employees", response.context)
        self.assertNotIn("total_departments", response.context)

    # PROTECT deletion
    def test_department_with_employee_cannot_be_deleted(self):
        with self.assertRaises(ProtectedError):
            self.department.delete()
        self.assertTrue(Employee.objects.filter(pk=self.employee.pk).exists())

    def test_manager_delete_protected_department_shows_error(self):
        self.client.force_login(self.manager)
        response = self.client.post(
            reverse("department_delete", args=[self.department.pk]),
            {"confirm_delete": "yes", "confirmation_text": "IT Lab"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Move employees before deleting")
        self.assertTrue(Department.objects.filter(pk=self.department.pk).exists())
        self.assertTrue(Employee.objects.filter(pk=self.employee.pk).exists())

    def test_empty_department_can_be_deleted_by_manager(self):
        empty = Department.objects.create(name="Empty Dept")
        self.client.force_login(self.manager)
        response = self.client.post(
            reverse("department_delete", args=[empty.pk]),
            {"confirm_delete": "yes", "confirmation_text": "Empty Dept"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Department.objects.filter(pk=empty.pk).exists())

    # Invalid employee form
    def test_invalid_employee_form_redisplays_with_errors(self):
        self.client.force_login(self.operator)
        response = self.client.post(reverse("employee_add"), {
            "name": "", "email": "not-an-email", "designation": "",
            "salary": "", "department": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertEqual(Employee.objects.count(), 1)

    # Logout
    def test_logout_redirects_to_login_and_protects_pages(self):
        self.client.force_login(self.manager)
        response = self.client.post(reverse("logout"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)
        response = self.client.get(reverse("department_list"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_login_then_dashboard(self):
        response = self.client.post(reverse("login"), {
            "username": "manager1", "password": "test-pass-12345",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)
