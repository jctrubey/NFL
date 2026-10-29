from rest_framework import viewsets, filters
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import NFLTeam, College
from .serializers import NFLTeamSerializer, CollegeSerializer


class NFLTeamViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for listing and retrieving NFL teams.
    Supports filtering by conference and division, and searching by team name/city.
    """
    queryset = NFLTeam.objects.all()
    serializer_class = NFLTeamSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['abbreviation', 'city', 'name', 'conference', 'division']
    ordering_fields = ['city', 'name', 'conference', 'division', 'wins', 'losses']

    def get_queryset(self):
        qs = super().get_queryset()
        conference = self.request.query_params.get('conference')
        division = self.request.query_params.get('division')

        if conference:
            qs = qs.filter(conference__iexact=conference)
        if division:
            qs = qs.filter(division__iexact=division)
        return qs

    def get_object(self):
        lookup = self.kwargs.get(self.lookup_field or 'pk')
        obj = NFLTeam.objects.filter(abbreviation__iexact=lookup).first()
        if not obj:
            obj = NFLTeam.objects.filter(name__iexact=lookup).first()
        if not obj:
            return super().get_object()
        return obj


class CollegeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for listing and retrieving college athletic programs.
    Supports filtering by conference and ranked status, and searching by name/mascot.
    """
    queryset = College.objects.all()
    serializer_class = CollegeSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'abbreviation', 'mascot', 'conference', 'division']
    ordering_fields = ['rank', 'name', 'conference', 'wins', 'losses']

    def get_queryset(self):
        qs = super().get_queryset()
        conference = self.request.query_params.get('conference')
        ranked = self.request.query_params.get('ranked')

        if conference:
            qs = qs.filter(conference__iexact=conference)
        if ranked in ['true', '1', 'True']:
            qs = qs.filter(rank__isnull=False)
        return qs

    def get_object(self):
        lookup = self.kwargs.get(self.lookup_field or 'pk')
        if str(lookup).isdigit():
            return get_object_or_404(College, pk=lookup)
        obj = College.objects.filter(
            Q(abbreviation__iexact=lookup) |
            Q(name__iexact=lookup)
        ).first()
        if not obj:
            raise get_object_or_404(College, pk=lookup)
        return obj
