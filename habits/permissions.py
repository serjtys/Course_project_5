from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """
    Разрешение, позволяющее доступ только владельцу объекта.
    """

    def has_object_permission(self, request, view, obj):
        # Разрешаем доступ только если пользователь - владелец привычки
        return obj.user == request.user
