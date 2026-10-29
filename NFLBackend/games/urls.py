from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NFLGameViewSet, CollegeGameViewSet

router = DefaultRouter()
router.register('nfl', NFLGameViewSet, basename='nfl-game')
router.register('college', CollegeGameViewSet, basename='college-game')

urlpatterns = [
    path('', include(router.urls)),
]

