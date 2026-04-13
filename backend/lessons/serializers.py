from rest_framework import serializers

from .models import Lesson, LessonProgress


class LessonSerializer(serializers.ModelSerializer):
    teacher_name = serializers.SerializerMethodField(read_only=True)
    subject_name = serializers.CharField(source="subject.name", read_only=True)
    class_name = serializers.CharField(source="class_assigned.name", read_only=True)

    class Meta:
        model = Lesson
        fields = (
            "id",
            "title",
            "subject",
            "subject_name",
            "class_assigned",
            "class_name",
            "teacher",
            "teacher_name",
            "description",
            "lesson_type",
            "content_url",
            "order",
            "is_published",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "teacher", "created_at", "updated_at")

    def get_teacher_name(self, obj: Lesson) -> str:
        user = obj.teacher
        return user.get_full_name() or user.username


class LessonProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonProgress
        fields = (
            "id",
            "student",
            "lesson",
            "status",
            "completed_at",
            "score",
        )
        read_only_fields = ("id", "student", "lesson", "completed_at")


class CompleteLessonSerializer(serializers.Serializer):
    score = serializers.IntegerField(
        min_value=0, max_value=100, required=False, allow_null=True
    )
