from django.contrib import admin
from django.urls import path, include # ← Agregar include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inicio.urls')), # ← Nueva línea para conectar tu app
]