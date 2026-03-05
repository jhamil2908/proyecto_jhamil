from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('gato/', views.gato, name='gato'),
    path('perro/', views.perro, name='perro'),
]