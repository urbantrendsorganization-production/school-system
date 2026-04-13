"""Subject model — a course taught in a specific class by a specific teacher."""

from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=64)
    code = models.CharField(max_length=16)
    class_assigned = models.ForeignKey(
        "classes.Class",
        related_name="subjects",
        on_delete=models.CASCADE,
    )
    teacher = models.ForeignKey(
        "teachers.Teacher",
        related_name="primary_subjects",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ("code",)
        constraints = [
            models.UniqueConstraint(
                fields=("code", "class_assigned"),
                name="unique_subject_code_per_class",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.code} - {self.name}"
