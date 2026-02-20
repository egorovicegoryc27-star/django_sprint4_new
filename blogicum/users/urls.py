from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    # Только регистрация, остальное берем из django.contrib.auth.urls
    path('registration/', views.RegistrationView.as_view(), name='registration'),
]