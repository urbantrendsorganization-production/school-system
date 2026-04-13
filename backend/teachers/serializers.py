from rest_framework import serializers

from accounts.serializers import UserSerializer

from .models import Teacher


class TeacherSerializer(serializers.ModelSerializer):
    user_detail = UserSerializer(source="user", read_only=True)

    class Meta:
        model = Teacher
        fields = (
            "id",
            "user",
            "user_detail",
            "employee_id",
            "subjects",
            "classes",
        )
