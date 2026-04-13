from rest_framework import viewsets

from academyos.permissions import IsAdminOrReadOnly

from .models import Class
from .serializers import ClassSerializer


class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.select_related("teacher", "teacher__user").all()
    serializer_class = ClassSerializer
    permission_classes = (IsAdminOrReadOnly,)
    filterset_fields = ("grade_level", "academic_year", "teacher")
    search_fields = ("name", "academic_year")
    ordering_fields = ("grade_level", "academic_year", "name")
