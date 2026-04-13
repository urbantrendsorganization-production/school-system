"""Shared role-based permission classes for AcademyOS."""

from rest_framework.permissions import BasePermission

from accounts.models import User


class _RolePermission(BasePermission):
    """Base class for role-gated access."""

    required_role: str = ""

    def has_permission(self, request, view) -> bool:
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and getattr(user, "role", None) == self.required_role
        )


class IsAdmin(_RolePermission):
    required_role = User.Roles.ADMIN


class IsTeacher(_RolePermission):
    required_role = User.Roles.TEACHER


class IsParent(_RolePermission):
    required_role = User.Roles.PARENT


class IsStudent(_RolePermission):
    required_role = User.Roles.STUDENT


class IsAdminOrReadOnly(BasePermission):
    """Allow authenticated read, admin-only write."""

    SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}

    def has_permission(self, request, view) -> bool:
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if request.method in self.SAFE_METHODS:
            return True
        return getattr(user, "role", None) == User.Roles.ADMIN
