from django.urls import path
from . import views

urlpatterns = [
    path('api/plan/', views.plan_trip, name='plan_trip'),
    path('', views.frontend, name='frontend'),
]
