from rest_framework import viewsets, filters
from .models import NFLTeam, College
from .serializers import NFLTeamSerializer, CollegeSerializer


class NFLTeamViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for listing and retrieving NFL teams."""
    queryset = NFLTeam.objects.all()
    serializer_class = NFLTeamSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['abbreviation', 'city', 'name', 'conference', 'division']
    ordering_fields = ['city', 'name', 'conference', 'division']


class CollegeViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for listing and retrieving college athletic programs."""
    queryset = College.objects.all()
    serializer_class = CollegeSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'abbreviation', 'mascot', 'conference']
    ordering_fields = ['name', 'conference']

