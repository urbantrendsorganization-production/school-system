"""Academic term / semester model."""

from django.core.exceptions import ValidationError
from django.db import models, transaction


class AcademicTerm(models.Model):
    name = models.CharField(max_length=64)
    start_date = models.DateField()
    end_date = models.DateField()
    academic_year = models.CharField(max_length=9)
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ("-academic_year", "start_date")
        constraints = [
            models.UniqueConstraint(
                fields=("name", "academic_year"),
                name="unique_term_per_year",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.name} {self.academic_year}"

    def clean(self) -> None:
        if self.start_date and self.end_date and self.start_date >= self.end_date:
            raise ValidationError("start_date must be before end_date.")

    def save(self, *args, **kwargs) -> None:
        self.full_clean()
        with transaction.atomic():
            if self.is_current:
                # Only one current term school-wide.
                AcademicTerm.objects.exclude(pk=self.pk).filter(
                    is_current=True
                ).update(is_current=False)
            super().save(*args, **kwargs)
