from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Habit
from .permissions import IsOwner
from .serializers import HabitSerializer


class HabitViewSet(viewsets.ModelViewSet):
    """
    ViewSet для CRUD операций с привычками пользователя
    """

    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        # Пользователь видит только свои привычки
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Автоматически назначаем текущего пользователя как владельца
        serializer.save(user=self.request.user)


class PublicHabitViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet только для чтения публичных привычек
    """

    serializer_class = HabitSerializer
    permission_classes = [permissions.AllowAny]  # Доступно без авторизации

    def get_queryset(self):
        # Только публичные привычки
        return Habit.objects.filter(is_public=True)
