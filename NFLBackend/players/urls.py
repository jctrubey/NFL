from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PlayerViewSet,
    CombineMetricViewSet,
    PassingStatViewSet,
    RushingStatViewSet,
    ReceivingStatViewSet,
    DefensiveStatViewSet,
)

router = DefaultRouter()
router.register(r'players', PlayerViewSet, basename='player')
router.register(r'combine-metrics', CombineMetricViewSet, basename='combine-metric')
router.register(r'stats/passing', PassingStatViewSet, basename='stat-passing')
router.register(r'stats/rushing', RushingStatViewSet, basename='stat-rushing')
router.register(r'stats/receiving', ReceivingStatViewSet, basename='stat-receiving')
router.register(r'stats/defensive', DefensiveStatViewSet, basename='stat-defensive')

urlpatterns = [
    path('', include(router.urls)),
]

