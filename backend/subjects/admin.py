from django.contrib import admin

from .models import Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "class_assigned", "teacher")
    list_filter = ("class_assigned",)
    search_fields = ("name", "code")
