# bible/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.bible_verse, name='bible_verse'),
]