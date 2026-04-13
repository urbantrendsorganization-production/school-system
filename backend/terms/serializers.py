from rest_framework import serializers

from .models import AcademicTerm


class AcademicTermSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicTerm
        fields = (
            "id",
            "name",
            "start_date",
            "end_date",
            "academic_year",
            "is_current",
        )

    def validate(self, attrs):
        start = attrs.get("start_date", getattr(self.instance, "start_date", None))
        end = attrs.get("end_date", getattr(self.instance, "end_date", None))
        if start and end and start >= end:
            raise serializers.ValidationError(
                {"end_date": "end_date must be after start_date."}
            )
        return attrs
