"""Student and Parent profile models.

Parent lives here rather than in its own app so Student's FK ordering stays
clean (Student -> Parent -> Student would be circular across apps).
"""

from django.conf import settings
from django.db import models


class Parent(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="parent_profile",
    )
    # ``children`` reverse-resolves via Student.parent FK; this M2M is an
    # additional explicit link for guardianship cases (e.g. stepparent)
    # where multiple parents share a child without owning the FK.
    children = models.ManyToManyField(
        "students.Student",
        related_name="guardians",
        blank=True,
    )

    class Meta:
        ordering = ("user__last_name", "user__first_name")

    def __str__(self) -> str:
        return f"Parent: {self.user.get_full_name() or self.user.username}"


class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile",
    )
    admission_number = models.CharField(max_length=32, unique=True)
    date_of_birth = models.DateField()
    class_assigned = models.ForeignKey(
        "classes.Class",
        related_name="students",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    parent = models.ForeignKey(
        "students.Parent",
        related_name="primary_children",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ("admission_number",)
        indexes = [
            models.Index(fields=("admission_number",)),
        ]

    def __str__(self) -> str:
        full = self.user.get_full_name() or self.user.username
        return f"{full} [{self.admission_number}]"
