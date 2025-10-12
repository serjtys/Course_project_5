from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Тестовая команда для проверки"

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS(
                "✅ Команда работает! Приложение habits зарегистрировано!"
            )
        )
