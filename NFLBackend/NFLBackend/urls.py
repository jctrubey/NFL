"""
URL configuration for NFLBackend project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/teams/', include('teams.urls')),
    path('api/', include('players.urls')),
]
