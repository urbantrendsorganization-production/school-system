"""Teacher profile model — one-to-one with User."""

from django.conf import settings
from django.db import models


class Teacher(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="teacher_profile",
    )
    employee_id = models.CharField(max_length=32, unique=True)
    subjects = models.ManyToManyField(
        "subjects.Subject",
        related_name="taught_by",
        blank=True,
    )
    classes = models.ManyToManyField(
        "classes.Class",
        related_name="taught_by",
        blank=True,
    )

    class Meta:
        ordering = ("employee_id",)

    def __str__(self) -> str:
        return f"{self.user.get_full_name() or self.user.username} [{self.employee_id}]"
