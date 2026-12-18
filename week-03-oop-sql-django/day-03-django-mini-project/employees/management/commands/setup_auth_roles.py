"""Manager/Operator groups aur test users banane ka repeatable setup.

Password kabhi code mein hardcode nahi hota. Chalane se pehle environment
variables set karein (ya command arguments dein):

    MANAGER_PASSWORD=... OPERATOR_PASSWORD=... python manage.py setup_auth_roles

ya

    python manage.py setup_auth_roles --manager-password ... --operator-password ...

Command dobara chalana safe hai: groups/permissions update ho jate hain,
users dobara nahi bante, sirf password aur group membership reset hoti hai.
"""
import os

from django.contrib.auth.models import Group, Permission, User
from django.core.management.base import BaseCommand, CommandError

ROLE_PERMISSIONS = {
    "Manager": ["add_department", "view_department", "change_department", "delete_department"],
    "Operator": ["add_employee", "view_employee", "change_employee", "delete_employee"],
}
ROLE_USERS = {"Manager": "manager1", "Operator": "operator1"}


class Command(BaseCommand):
    help = "Manager/Operator groups aur manager1/operator1 users banata hai (password env/argument se)."

    def add_arguments(self, parser):
        parser.add_argument("--manager-password", default=None)
        parser.add_argument("--operator-password", default=None)

    def handle(self, *args, **options):
        passwords = {
            "Manager": options["manager_password"] or os.environ.get("MANAGER_PASSWORD"),
            "Operator": options["operator_password"] or os.environ.get("OPERATOR_PASSWORD"),
        }
        missing = [role for role, pw in passwords.items() if not pw]
        if missing:
            raise CommandError(
                "Password missing for: " + ", ".join(missing) +
                ". Set MANAGER_PASSWORD / OPERATOR_PASSWORD environment variables "
                "or pass --manager-password / --operator-password."
            )

        for role, codenames in ROLE_PERMISSIONS.items():
            group, _ = Group.objects.get_or_create(name=role)
            permissions = Permission.objects.filter(
                content_type__app_label="employees", codename__in=codenames
            )
            if permissions.count() != len(codenames):
                raise CommandError(
                    f"{role} permissions nahi milein. Pehle 'python manage.py migrate' chalao."
                )
            group.permissions.set(permissions)

            username = ROLE_USERS[role]
            user, created = User.objects.get_or_create(username=username)
            user.set_password(passwords[role])
            user.is_active = True
            user.is_staff = False
            user.is_superuser = False
            user.save()
            user.groups.set([group])
            user.user_permissions.clear()
            self.stdout.write(self.style.SUCCESS(
                f"{role}: group ready, user '{username}' {'created' if created else 'updated'}."
            ))
