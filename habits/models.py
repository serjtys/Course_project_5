from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Habit(models.Model):
    """
    Модель привычки согласно ТЗ
    """

    # Создатель привычки - связь с пользователем
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="пользователь",
        related_name="habits",
    )

    # Место выполнения привычки
    place = models.CharField(max_length=255, verbose_name="место")

    # Время выполнения привычки
    time = models.TimeField(verbose_name="время")

    # Действие, которое представляет привычка
    action = models.CharField(max_length=255, verbose_name="действие")

    # Признак приятной привычки (True - приятная, False - полезная)
    is_pleasant = models.BooleanField(
        default=False, verbose_name="признак приятной привычки"
    )

    # Связанная привычка (для полезных привычек)
    related_habit = models.ForeignKey(
        "self",  # Ссылка на эту же модель
        on_delete=models.SET_NULL,  # При удалении связанной привычки ставим NULL
        null=True,
        blank=True,
        verbose_name="связанная привычка",
        related_name="related_habits",
    )

    # Периодичность выполнения в днях
    frequency = models.PositiveIntegerField(
        default=1,
        verbose_name="периодичность (в днях)",
        help_text="Периодичность выполнения привычки в днях",
    )

    # Вознаграждение за выполнение
    reward = models.CharField(
        max_length=255, blank=True, null=True, verbose_name="вознаграждение"
    )

    # Время на выполнение в секундах (макс. 120 секунд по ТЗ)
    estimated_time = models.PositiveIntegerField(
        verbose_name="время на выполнение (в секундах)", help_text="Время в секундах"
    )

    # Признак публичности привычки
    is_public = models.BooleanField(default=False, verbose_name="признак публичности")

    # Дата создания привычки
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="дата создания")

    # Дата последнего выполнения (для отслеживания периодичности)
    last_completed = models.DateTimeField(
        blank=True, null=True, verbose_name="дата последнего выполнения"
    )

    def clean(self):
        """
        Валидация на уровне модели (вызывается при save() в админке и forms)
        """
        errors = {}

        # Валидация 1: Время выполнения не больше 120 секунд
        if self.estimated_time > 120:
            errors["estimated_time"] = "Время выполнения не может превышать 120 секунд."

        # Валидация 2: Периодичность не реже чем 1 раз в 7 дней
        if self.frequency > 7:
            errors["frequency"] = "Нельзя выполнять привычку реже, чем 1 раз в 7 дней."

        # Валидация 3: У приятной привычки не может быть вознаграждения или связанной привычки
        if self.is_pleasant:
            if self.reward:
                errors["reward"] = "У приятной привычки не может быть вознаграждения."
            if self.related_habit:
                errors["related_habit"] = (
                    "У приятной привычки не может быть связанной привычки."
                )

        # Валидация 4: В связанные привычки могут попадать только приятные привычки
        if self.related_habit and not self.related_habit.is_pleasant:
            errors["related_habit"] = "Связанная привычка должна быть приятной."

        # Валидация 5: Нельзя одновременно указывать и связанную привычку и вознаграждение
        if self.related_habit and self.reward:
            errors["reward"] = (
                "Нельзя указывать одновременно вознаграждение и связанную привычку."
            )
            errors["related_habit"] = (
                "Нельзя указывать одновременно вознаграждение и связанную привычку."
            )

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        """
        Переопределяем save для вызова валидации
        """
        self.full_clean()  # Вызывает clean() метод
        super().save(*args, **kwargs)

    def __str__(self):
        """
        Строковое представление привычки по шаблону из ТЗ
        """
        return f"Я буду {self.action} в {self.time} в {self.place}"

    class Meta:
        verbose_name = "привычка"
        verbose_name_plural = "привычки"
        ordering = ["-created_at"]  # Сортировка по дате создания (новые сверху)
