from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("report/<int:pk>/", views.report, name="report"),
    path("history/", views.history, name="history"),
    path("faq/", views.faq, name="faq"),
]