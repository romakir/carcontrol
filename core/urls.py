from django.urls import path
from . import views

urlpatterns = [
    path('cars/', views.public_car_list, name='public_car_list'),
]
