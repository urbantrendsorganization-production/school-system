from rest_framework import viewsets

from academyos.permissions import IsAdminOrReadOnly

from .models import AcademicTerm
from .serializers import AcademicTermSerializer


class AcademicTermViewSet(viewsets.ModelViewSet):
    queryset = AcademicTerm.objects.all()
    serializer_class = AcademicTermSerializer
    permission_classes = (IsAdminOrReadOnly,)
    filterset_fields = ("academic_year", "is_current")
    search_fields = ("name", "academic_year")
    ordering_fields = ("start_date", "end_date", "academic_year")
