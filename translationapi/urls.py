from django.urls import path

from .views import TranslateView, StatusView

urlpatterns = [
    path("translate/", TranslateView.as_view(), name="translate"),
    path("status/<str:task_id>/", StatusView.as_view(), name="status"),
]
