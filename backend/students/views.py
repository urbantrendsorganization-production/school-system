from rest_framework import viewsets

from academyos.permissions import IsAdmin

from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related(
        "user", "class_assigned", "parent", "parent__user"
    ).all()
    serializer_class = StudentSerializer
    permission_classes = (IsAdmin,)
    filterset_fields = ("class_assigned", "parent")
    search_fields = (
        "admission_number",
        "user__username",
        "user__first_name",
        "user__last_name",
    )
    ordering_fields = ("admission_number",)
