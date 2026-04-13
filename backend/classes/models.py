"""Class (classroom/cohort) model."""

from django.conf import settings
from django.db import models


class Class(models.Model):
    """A class/cohort within an academic year (e.g. 'Grade 4 - Blue 2026')."""

    name = models.CharField(max_length=64)
    grade_level = models.PositiveSmallIntegerField(
        help_text="Numeric grade level, e.g. 1..8"
    )
    teacher = models.ForeignKey(
        "teachers.Teacher",
        related_name="class_teacher_of",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Homeroom / class teacher.",
    )
    academic_year = models.CharField(
        max_length=9,
        help_text="E.g. '2026' or '2026-2027'.",
    )

    class Meta:
        verbose_name_plural = "Classes"
        ordering = ("academic_year", "grade_level", "name")
        constraints = [
            models.UniqueConstraint(
                fields=("name", "academic_year"),
                name="unique_class_per_year",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.academic_year})"
