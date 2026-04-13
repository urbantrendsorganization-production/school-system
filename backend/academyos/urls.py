"""AcademyOS root URL configuration."""

from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from classes.views import ClassViewSet
from students.views import StudentViewSet
from subjects.views import SubjectViewSet
from teachers.views import TeacherViewSet
from terms.views import AcademicTermViewSet

router = DefaultRouter()
router.register(r"students", StudentViewSet, basename="student")
router.register(r"teachers", TeacherViewSet, basename="teacher")
router.register(r"classes", ClassViewSet, basename="class")
router.register(r"subjects", SubjectViewSet, basename="subject")
router.register(r"terms", AcademicTermViewSet, basename="term")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include(router.urls)),
]
