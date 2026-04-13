"""Lesson content and per-student progress tracking."""

import uuid

from django.conf import settings
from django.db import models


class Lesson(models.Model):
    """A single unit of teaching content attached to a class + subject."""

    class LessonType(models.TextChoices):
        VIDEO = "video", "Video"
        PDF = "pdf", "PDF"
        QUIZ = "quiz", "Quiz"
        ACTIVITY = "activity", "Activity"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    subject = models.ForeignKey(
        "subjects.Subject",
        related_name="lessons",
        on_delete=models.CASCADE,
    )
    class_assigned = models.ForeignKey(
        "classes.Class",
        related_name="lessons",
        on_delete=models.CASCADE,
    )
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="authored_lessons",
        on_delete=models.CASCADE,
        limit_choices_to={"role": "teacher"},
    )
    description = models.TextField(blank=True)
    lesson_type = models.CharField(
        max_length=16,
        choices=LessonType.choices,
        default=LessonType.VIDEO,
    )
    content_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Lesson"
        verbose_name_plural = "Lessons"
        ordering = ("class_assigned", "subject", "order", "created_at")
        indexes = [
            models.Index(fields=("class_assigned", "is_published")),
            models.Index(fields=("teacher",)),
        ]

    def __str__(self) -> str:
        return f"{self.title} ({self.get_lesson_type_display()})"


class LessonProgress(models.Model):
    """Tracks whether a student has started, is working on, or completed a lesson."""

    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Not Started"
        IN_PROGRESS = "in_progress", "In Progress"
        COMPLETED = "completed", "Completed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="lesson_progress",
        on_delete=models.CASCADE,
        limit_choices_to={"role": "student"},
    )
    lesson = models.ForeignKey(
        Lesson,
        related_name="progress_records",
        on_delete=models.CASCADE,
    )
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.NOT_STARTED,
    )
    completed_at = models.DateTimeField(null=True, blank=True)
    score = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        verbose_name = "Lesson Progress"
        verbose_name_plural = "Lesson Progress"
        ordering = ("-completed_at",)
        constraints = [
            models.UniqueConstraint(
                fields=("student", "lesson"),
                name="unique_progress_per_student_lesson",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.student} -> {self.lesson} [{self.status}]"
