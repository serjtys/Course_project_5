from rest_framework import serializers

from .models import Habit
from .validators import validate_habit


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = [
            "id",
            "user",
            "place",
            "time",
            "action",
            "is_pleasant",
            "related_habit",
            "frequency",
            "reward",
            "estimated_time",
            "is_public",
            "created_at",
        ]
        read_only_fields = ["user", "created_at"]

    def validate(self, data):
        # Применяем кастомные валидаторы
        return validate_habit(data)
