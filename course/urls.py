from django.urls import path

from .views import create_course

urlpatterns = [
    path('register/', create_course)
]