import logging

import requests
from celery import shared_task
from django.conf import settings
from django.utils import timezone

from .models import Habit

logger = logging.getLogger(__name__)


@shared_task
def send_habit_reminders():
    """
    Основная задача для отправки напоминаний
    """
    logger.info("🔔 ЗАПУСК: Проверяем привычки для напоминания...")
    print("🔔 ЗАПУСК: Проверяем привычки для напоминания...")

    now = timezone.now()
    current_time = now.time().replace(second=0, microsecond=0)

    logger.info(f"🕐 Текущее время: {current_time}")
    print(f"🕐 Текущее время: {current_time}")

    # ВСЕ привычки для отладки
    all_habits = Habit.objects.all()
    logger.info(f"📊 Всего привычек в базе: {all_habits.count()}")
    print(f"📊 Всего привычек в базе: {all_habits.count()}")

    for habit in all_habits:
        logger.info(
            f"🔍 Проверяем: '{habit.action}' в {habit.time} (пользователь: {habit.user.username})"
        )
        print(
            f"🔍 Проверяем: '{habit.action}' в {habit.time} (пользователь: {habit.user.username})"
        )

    # Привычки с подходящим временем
    habits_to_check = Habit.objects.filter(
        time__hour=current_time.hour,
        time__minute=current_time.minute,
    )

    logger.info(f"⏰ Найдено привычек с подходящим временем: {habits_to_check.count()}")
    print(f"⏰ Найдено привычек с подходящим временем: {habits_to_check.count()}")

    for habit in habits_to_check:
        logger.info(f"📨 Обрабатываем: {habit.action}")
        print(f"📨 Обрабатываем: {habit.action}")

        # Проверяем периодичность
        should_remind = check_habit_frequency(habit, now)
        if should_remind:
            logger.info(f"✅ Отправляем напоминание: {habit.action}")
            print(f"✅ Отправляем напоминание: {habit.action}")
            send_telegram_reminder.delay(habit.id)
        else:
            logger.info(f"⏭️ Пропускаем (не пора): {habit.action}")
            print(f"⏭️ Пропускаем (не пора): {habit.action}")

    logger.info("🏁 ПРОВЕРКА ЗАВЕРШЕНА")
    print("🏁 ПРОВЕРКА ЗАВЕРШЕНА")


def check_habit_frequency(habit, current_time):
    """Проверяет периодичность выполнения привычки"""
    if not habit.last_completed:
        return True

    days_passed = (current_time.date() - habit.last_completed.date()).days
    should_remind = days_passed >= habit.frequency

    print(
        f"   Периодичность: {habit.frequency} дней, прошло: {days_passed} дней, напоминать: {should_remind}"
    )
    return should_remind


@shared_task
def send_telegram_reminder(habit_id):
    """Отправка уведомления в Telegram"""
    try:
        habit = Habit.objects.get(id=habit_id)
        user = habit.user

        print(
            f"🤖 Отправка Telegram для {user.username}, chat_id: {user.telegram_chat_id}"
        )

        if not user.telegram_chat_id:
            print(f"❌ Нет chat_id у пользователя {user.username}")
            return False

        message = f"🔔 **Напоминание о привычке!**\n\n*Что:* {habit.action}\n*Где:* {habit.place}\n*Время на выполнение:* {habit.estimated_time} секунд"

        telegram_bot_token = settings.TELEGRAM_BOT_TOKEN
        url = f"https://api.telegram.org/bot{telegram_bot_token}/sendMessage"

        payload = {
            "chat_id": user.telegram_chat_id,
            "text": message,
            "parse_mode": "Markdown",
        }

        print(f"📤 Отправляем запрос в Telegram...")
        response = requests.post(url, json=payload, timeout=10)

        if response.status_code == 200:
            print(f"✅ Уведомление отправлено пользователю {user.username}")
            habit.last_completed = timezone.now()
            habit.save()
            return True
        else:
            print(f"❌ Ошибка Telegram: {response.status_code} - {response.text}")
            return False

    except Exception as e:
        print(f"💥 Ошибка при отправке: {e}")
        return False


@shared_task
def test_task():
    """Тестовая задача"""
    print("🎉 Celery работает! Тестовая задача выполнена!")
    return "Успех"
