"""Custom User model for AcademyOS.

Uses UUID primary keys and a ``role`` field that gates portal access.
"""

import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT = "student", "Student"
        TEACHER = "teacher", "Teacher"
        PARENT = "parent", "Parent"
        ADMIN = "admin", "Admin"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(
        max_length=16,
        choices=Roles.choices,
        default=Roles.STUDENT,
        help_text="Determines which portal the user can access.",
    )
    phone = models.CharField(max_length=32, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    email = models.EmailField(unique=True)

    class Meta:
        ordering = ("username",)
        indexes = [
            models.Index(fields=("role",)),
            models.Index(fields=("email",)),
        ]

    def __str__(self) -> str:
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
