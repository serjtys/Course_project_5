from rest_framework import serializers


def validate_habit(data):
    """
    Основной валидатор для привычек
    """

    # Валидация 1: Нельзя одновременно связанную привычку и вознаграждение
    related_habit = data.get("related_habit")
    reward = data.get("reward")

    if related_habit and reward:
        raise serializers.ValidationError(
            {
                "non_field_errors": [
                    "Нельзя указывать одновременно вознаграждение и связанную привычку."
                ]
            }
        )

    # Валидация 2: Время выполнения <= 120 секунд
    estimated_time = data.get("estimated_time")
    if estimated_time and estimated_time > 120:
        raise serializers.ValidationError(
            {"estimated_time": ["Время выполнения не может превышать 120 секунд."]}
        )

    # Валидация 3: Периодичность от 1 до 7 дней
    frequency = data.get("frequency", 1)
    if frequency > 7:
        raise serializers.ValidationError(
            {"frequency": ["Нельзя выполнять привычку реже, чем 1 раз в 7 дней."]}
        )

    # Валидация 4: Связанная привычка должна быть приятной
    if related_habit and not related_habit.is_pleasant:
        raise serializers.ValidationError(
            {"related_habit": ["Связанная привычка должна быть приятной."]}
        )

    # Валидация 5: У приятной привычки не может быть вознаграждения или связанной привычки
    is_pleasant = data.get("is_pleasant", False)
    if is_pleasant:
        if reward:
            raise serializers.ValidationError(
                {"reward": ["У приятной привычки не может быть вознаграждения."]}
            )
        if related_habit:
            raise serializers.ValidationError(
                {
                    "related_habit": [
                        "У приятной привычки не может быть связанной привычки."
                    ]
                }
            )

    return data
