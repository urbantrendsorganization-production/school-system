from django.contrib import admin

from .models import Parent, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("admission_number", "user", "class_assigned", "parent")
    list_filter = ("class_assigned",)
    search_fields = ("admission_number", "user__username", "user__email")


@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ("user",)
    search_fields = ("user__username", "user__email")
    filter_horizontal = ("children",)
