from rest_framework import serializers

from accounts.serializers import UserSerializer

from .models import Parent, Student


class StudentSerializer(serializers.ModelSerializer):
    user_detail = UserSerializer(source="user", read_only=True)

    class Meta:
        model = Student
        fields = (
            "id",
            "user",
            "user_detail",
            "admission_number",
            "date_of_birth",
            "class_assigned",
            "parent",
        )


class ParentSerializer(serializers.ModelSerializer):
    user_detail = UserSerializer(source="user", read_only=True)

    class Meta:
        model = Parent
        fields = ("id", "user", "user_detail", "children")
