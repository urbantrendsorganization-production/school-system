from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("teachers", "0001_initial"),
        ("subjects", "0001_initial"),
        ("classes", "0002_class_teacher"),
    ]

    operations = [
        migrations.AddField(
            model_name="teacher",
            name="subjects",
            field=models.ManyToManyField(
                blank=True, related_name="taught_by", to="subjects.subject"
            ),
        ),
        migrations.AddField(
            model_name="teacher",
            name="classes",
            field=models.ManyToManyField(
                blank=True, related_name="taught_by", to="classes.class"
            ),
        ),
    ]
