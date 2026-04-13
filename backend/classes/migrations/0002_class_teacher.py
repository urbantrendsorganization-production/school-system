from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("classes", "0001_initial"),
        ("teachers", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="class",
            name="teacher",
            field=models.ForeignKey(
                blank=True,
                help_text="Homeroom / class teacher.",
                null=True,
                on_delete=models.deletion.SET_NULL,
                related_name="class_teacher_of",
                to="teachers.teacher",
            ),
        ),
    ]
