from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import (
    Player,
    PlayerType,
    PhysicalMeasurement,
    CombineMetric,
    PassingStat,
    RushingStat,
    ReceivingStat,
    DefensiveStat,
)
from .serializers import (
    PlayerListSerializer,
    PlayerDetailSerializer,
    PhysicalMeasurementSerializer,
    CombineMetricSerializer,
    PassingStatSerializer,
    RushingStatSerializer,
    ReceivingStatSerializer,
    DefensiveStatSerializer,
)


class PlayerViewSet(viewsets.ModelViewSet):
    """
    API endpoint for viewing and editing players (college prospects and NFL players).
    Supports filtering by type, position, team, and draft year.
    """
    queryset = Player.objects.select_related(
        'measurements',
        'combine_metrics',
        'college',
        'nfl_team'
    ).prefetch_related(
        'passingstat_set',
        'rushingstat_set',
        'receivingstat_set',
        'defensivestat_set'
    ).all()
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        'first_name',
        'last_name',
        'college__name',
        'college__abbreviation',
        'nfl_team__abbreviation',
        'nfl_team__name',
        'nfl_team__city'
    ]
    ordering_fields = ['last_name', 'draft_year', 'draft_pick']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return PlayerDetailSerializer
        return PlayerListSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        player_type = self.request.query_params.get('player_type')
        position = self.request.query_params.get('position')
        draft_year = self.request.query_params.get('draft_year')
        team = self.request.query_params.get('team')
        is_free_agent = self.request.query_params.get('is_free_agent')

        if player_type:
            types = [t.strip().upper() for t in player_type.split(',')]
            if 'NFL_PROS' in types:
                types.remove('NFL_PROS')
                types.extend([PlayerType.NFL_PLAYER, PlayerType.FREE_AGENT])
            qs = qs.filter(player_type__in=types)

        if is_free_agent is not None:
            if is_free_agent.lower() in ['true', '1']:
                qs = qs.filter(player_type=PlayerType.FREE_AGENT)
            elif is_free_agent.lower() in ['false', '0']:
                qs = qs.filter(player_type=PlayerType.NFL_PLAYER)

        if position:
            qs = qs.filter(position=position.upper())
        if draft_year:
            qs = qs.filter(draft_year=draft_year)
        if team:
            qs = qs.filter(nfl_team__abbreviation__iexact=team)

        college = self.request.query_params.get('college')
        if college:
            if college.isdigit():
                qs = qs.filter(college_id=college)
            else:
                qs = qs.filter(
                    Q(college__name__icontains=college) |
                    Q(college__abbreviation__iexact=college)
                )

        return qs

    @action(detail=False, methods=['get'])
    def prospects(self, request):
        """Convenience endpoint returning only college prospects."""
        prospects = self.get_queryset().filter(player_type=PlayerType.COLLEGE_PROSPECT)
        page = self.paginate_queryset(prospects)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(prospects, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def nfl_players(self, request):
        """Convenience endpoint returning active NFL players and free agents."""
        nfl_players = self.get_queryset().filter(
            player_type__in=[PlayerType.NFL_PLAYER, PlayerType.FREE_AGENT]
        )
        page = self.paginate_queryset(nfl_players)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(nfl_players, many=True)
        return Response(serializer.data)


class CombineMetricViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for querying combine/athletic testing metrics for D3 charts."""
    queryset = CombineMetric.objects.select_related('player').all()
    serializer_class = CombineMetricSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['forty_yard_dash', 'ras_score', 'vertical_jump_inches', 'broad_jump_inches']


class PassingStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PassingStat.objects.select_related('player').all()
    serializer_class = PassingStatSerializer


class RushingStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RushingStat.objects.select_related('player').all()
    serializer_class = RushingStatSerializer


class ReceivingStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ReceivingStat.objects.select_related('player').all()
    serializer_class = ReceivingStatSerializer


class DefensiveStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DefensiveStat.objects.select_related('player').all()
    serializer_class = DefensiveStatSerializer
