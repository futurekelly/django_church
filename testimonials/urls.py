# testimonials/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.testimonial_list, name='testimonial_list'),
    path('create/', views.create_testimonial, name='create_testimonial'),
]