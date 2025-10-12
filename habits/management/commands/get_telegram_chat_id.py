import requests
from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Простой способ получить Telegram Chat ID"

    def handle(self, *args, **options):
        # Берем токен из настроек
        token = getattr(settings, "TELEGRAM_BOT_TOKEN", None)

        if not token:
            self.stdout.write(
                self.style.ERROR("❌ TELEGRAM_BOT_TOKEN не настроен в settings.py")
            )
            self.stdout.write(
                self.style.WARNING("💡 Добавь TELEGRAM_BOT_TOKEN в config/settings.py")
            )
            return

        url = f"https://api.telegram.org/bot{token}/getUpdates"

        self.stdout.write("🔍 Получаю информацию о боте...")

        try:
            response = requests.get(url)
            data = response.json()

            if not data.get("ok"):
                self.stdout.write(self.style.ERROR("❌ Неверный токен бота"))
                return

            updates = data.get("result", [])

            if not updates:
                self.stdout.write(self.style.WARNING("🤔 Сообщений не найдено."))
                self.stdout.write(
                    self.style.WARNING(
                        "💡 Отправь любое сообщение своему боту и запусти команду снова"
                    )
                )
                return

            self.stdout.write(self.style.SUCCESS("📨 Найденные сообщения:"))

            for update in updates:
                if "message" in update:
                    chat = update["message"]["chat"]
                    self.stdout.write(
                        f"   👤 {chat.get('first_name', '')} {chat.get('last_name', '')} "
                        f"(@{chat.get('username', 'нет username')}) -> "
                        f"Chat ID: {chat['id']}"
                    )

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Ошибка: {e}"))
