"""Management command to seed test accounts for all 4 AcademyOS roles."""

from django.core.management.base import BaseCommand
from django.db import transaction

from accounts.models import User

SEED_USERS = [
    {
        "username": "admin",
        "email": "admin@academy.com",
        "password": "admin123",
        "role": User.Roles.ADMIN,
        "first_name": "School",
        "last_name": "Admin",
        "is_staff": True,
    },
    {
        "username": "teacher",
        "email": "teacher@academy.com",
        "password": "teacher123",
        "role": User.Roles.TEACHER,
        "first_name": "Jane",
        "last_name": "Teacher",
    },
    {
        "username": "parent",
        "email": "parent@academy.com",
        "password": "parent123",
        "role": User.Roles.PARENT,
        "first_name": "John",
        "last_name": "Parent",
    },
    {
        "username": "student",
        "email": "student@academy.com",
        "password": "student123",
        "role": User.Roles.STUDENT,
        "first_name": "Alex",
        "last_name": "Student",
    },
]


class Command(BaseCommand):
    help = "Seed test accounts for all 4 AcademyOS portals"

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing seed accounts before recreating them",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options["reset"]:
            emails = [u["email"] for u in SEED_USERS]
            deleted, _ = User.objects.filter(email__in=emails).delete()
            self.stdout.write(self.style.WARNING(f"Deleted {deleted} existing seed accounts."))

        created_count = 0
        skipped_count = 0

        for data in SEED_USERS:
            password = data.pop("password")
            email = data["email"]

            user, created = User.objects.get_or_create(
                email=email,
                defaults=data,
            )

            if created:
                user.set_password(password)
                user.save(update_fields=["password"])
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f"  Created  [{user.get_role_display():8}]  {email}  /  password: {password}"
                    )
                )
            else:
                skipped_count += 1
                self.stdout.write(
                    self.style.WARNING(f"  Skipped  [{user.get_role_display():8}]  {email}  (already exists)")
                )

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(f"Done. {created_count} created, {skipped_count} skipped."))
        self.stdout.write("")
        self.stdout.write("  Role     Email                    Password")
        self.stdout.write("  -------  -----------------------  -----------")
        for u in SEED_USERS:
            # password was popped above, re-define for display
            pw_map = {
                "admin@academy.com": "admin123",
                "teacher@academy.com": "teacher123",
                "parent@academy.com": "parent123",
                "student@academy.com": "student123",
            }
            self.stdout.write(f"  {u['role']:8}  {u['email']:23}  {pw_map[u['email']]}")
