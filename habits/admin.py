from django.contrib import admin

from .models import Habit


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "action",
        "user",
        "time",
        "place",
        "is_pleasant",
        "is_public",
        "created_at",
    )
    list_filter = ("is_pleasant", "is_public", "user", "created_at")
    search_fields = ("action", "place", "user__username")
    readonly_fields = ("created_at", "last_completed")
    list_per_page = 20

    fieldsets = (
        ("Основная информация", {"fields": ("user", "action", "place", "time")}),
        ("Тип привычки", {"fields": ("is_pleasant", "related_habit", "reward")}),
        ("Настройки", {"fields": ("frequency", "estimated_time", "is_public")}),
        (
            "Даты",
            {"fields": ("created_at", "last_completed"), "classes": ("collapse",)},
        ),
    )
