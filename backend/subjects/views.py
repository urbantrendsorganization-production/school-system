from rest_framework import viewsets

from academyos.permissions import IsAdminOrReadOnly

from .models import Subject
from .serializers import SubjectSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.select_related("class_assigned", "teacher").all()
    serializer_class = SubjectSerializer
    permission_classes = (IsAdminOrReadOnly,)
    filterset_fields = ("class_assigned", "teacher")
    search_fields = ("name", "code")
    ordering_fields = ("code", "name")
