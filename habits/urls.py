from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HabitViewSet, PublicHabitViewSet

app_name = "habits"

# Роутер для ViewSet'ов
router = DefaultRouter()
router.register(r"habits", HabitViewSet, basename="habits")

urlpatterns = [
    # Эндпоинты привычек (CRUD)
    path("", include(router.urls)),
    # Публичные привычки (только список)
    path(
        "public-habits/",
        PublicHabitViewSet.as_view({"get": "list"}),
        name="public-habits",
    ),
]
