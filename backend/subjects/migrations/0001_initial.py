from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("classes", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Subject",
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
                ("code", models.CharField(max_length=16)),
                (
                    "class_assigned",
                    models.ForeignKey(
                        on_delete=models.deletion.CASCADE,
                        related_name="subjects",
                        to="classes.class",
                    ),
                ),
            ],
            options={
                "ordering": ("code",),
            },
        ),
        migrations.AddConstraint(
            model_name="subject",
            constraint=models.UniqueConstraint(
                fields=("code", "class_assigned"),
                name="unique_subject_code_per_class",
            ),
        ),
    ]
