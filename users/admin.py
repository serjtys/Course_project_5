from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "telegram_chat_id", "is_staff", "date_joined")
    list_filter = ("is_staff", "is_superuser", "date_joined")
    search_fields = ("username", "email", "telegram_chat_id")

    fieldsets = UserAdmin.fieldsets + (
        ("Telegram", {"fields": ("telegram_chat_id", "telegram_username")}),
    )
