from django.contrib import admin

from .models import Class


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ("name", "grade_level", "academic_year", "teacher")
    list_filter = ("grade_level", "academic_year")
    search_fields = ("name",)
