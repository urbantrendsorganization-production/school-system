from rest_framework import viewsets

from academyos.permissions import IsAdmin

from .models import Teacher
from .serializers import TeacherSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.select_related("user").prefetch_related(
        "subjects", "classes"
    )
    serializer_class = TeacherSerializer
    permission_classes = (IsAdmin,)
    search_fields = ("employee_id", "user__username", "user__email")
    ordering_fields = ("employee_id",)
