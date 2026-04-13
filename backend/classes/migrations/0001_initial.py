from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Class",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=64)),
                (
                    "grade_level",
                    models.PositiveSmallIntegerField(
                        help_text="Numeric grade level, e.g. 1..8"
                    ),
                ),
                (
                    "academic_year",
                    models.CharField(
                        help_text="E.g. '2026' or '2026-2027'.", max_length=9
                    ),
                ),
            ],
            options={
                "verbose_name_plural": "Classes",
                "ordering": ("academic_year", "grade_level", "name"),
            },
        ),
        migrations.AddConstraint(
            model_name="class",
            constraint=models.UniqueConstraint(
                fields=("name", "academic_year"), name="unique_class_per_year"
            ),
        ),
    ]
