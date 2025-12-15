# chatbot/urls.py

from django.urls import path
from . import views

app_name = 'chatbot'

urlpatterns = [
    path('', views.index, name='index'),
    path('start_bot/', views.start_bot, name='start_bot'),
]
