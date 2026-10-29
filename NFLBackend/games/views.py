from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q, Case, When, Value, IntegerField
from .models import NFLGame, CollegeGame, GameStatus
from .serializers import NFLGameSerializer, CollegeGameSerializer


class NFLGameViewSet(viewsets.ModelViewSet):
    """
    API endpoint for viewing and managing NFL games, schedules,
    marquee matchups, and post-game team statistics.
    """
    queryset = NFLGame.objects.select_related('home_team', 'away_team').all()
    serializer_class = NFLGameSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        'home_team__abbreviation',
        'home_team__name',
        'home_team__city',
        'away_team__abbreviation',
        'away_team__name',
        'away_team__city',
        'overview',
        'stadium',
    ]
    ordering_fields = ['game_date', 'date_time', 'week', 'season']

    def get_queryset(self):
        qs = super().get_queryset()
        season = self.request.query_params.get('season')
        week = self.request.query_params.get('week')
        status = self.request.query_params.get('status')
        is_marquee = self.request.query_params.get('is_marquee')
        team = self.request.query_params.get('team')

        if season:
            qs = qs.filter(season=season)
        if week:
            qs = qs.filter(week=week)
        if status:
            qs = qs.filter(status=status.upper())
        if is_marquee is not None:
            if is_marquee.lower() in ['true', '1']:
                qs = qs.filter(is_marquee=True)
            elif is_marquee.lower() in ['false', '0']:
                qs = qs.filter(is_marquee=False)
        if team:
            qs = qs.filter(
                Q(home_team__abbreviation__iexact=team) |
                Q(away_team__abbreviation__iexact=team)
            )

        if not self.request.query_params.get('ordering'):
            status_order = Case(
                When(status=GameStatus.IN_PROGRESS, then=Value(0)),
                When(status=GameStatus.SCHEDULED, then=Value(1)),
                default=Value(2),
                output_field=IntegerField(),
            )
            qs = qs.annotate(status_order=status_order).order_by('status_order', 'game_date', 'date_time', 'id')

        return qs

    @action(detail=False, methods=['get'])
    def marquee(self, request):
        """Returns only featured/marquee NFL matchups."""
        marquee_games = self.get_queryset().filter(is_marquee=True)
        serializer = self.get_serializer(marquee_games, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def ticker(self, request):
        """
        Returns the 6 games closest to current date (Oct 29, 2026) for the ticker:
        1. Active games (IN_PROGRESS) displayed first.
        2. Upcoming scheduled games closest in chronological order.
        Limited to 6 games total.
        """
        import datetime
        current_date = datetime.date(2026, 10, 29)
        date_param = request.query_params.get('date')
        if date_param:
            try:
                current_date = datetime.date.fromisoformat(date_param)
            except ValueError:
                pass

        # 1. Currently active games
        active_games = list(
            self.get_queryset()
            .filter(status=GameStatus.IN_PROGRESS)
            .order_by('game_date', 'date_time', 'id')
        )

        # 2. Upcoming scheduled games on or after current_date
        remaining = 6 - len(active_games)
        scheduled_games = []
        if remaining > 0:
            scheduled_games = list(
                self.get_queryset()
                .filter(status=GameStatus.SCHEDULED, game_date__gte=current_date)
                .order_by('game_date', 'date_time', 'id')[:remaining]
            )

        ticker_games = (active_games + scheduled_games)[:6]
        serializer = self.get_serializer(ticker_games, many=True)
        return Response(serializer.data)


class CollegeGameViewSet(viewsets.ModelViewSet):
    """
    API endpoint for viewing and managing College games, schedules,
    marquee prospect matchups, and post-game team statistics.
    """
    queryset = CollegeGame.objects.select_related('home_team', 'away_team').all()
    serializer_class = CollegeGameSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        'home_team__name',
        'home_team__abbreviation',
        'away_team__name',
        'away_team__abbreviation',
        'overview',
        'stadium',
    ]
    ordering_fields = ['game_date', 'date_time', 'week', 'season']

    def get_queryset(self):
        qs = super().get_queryset()
        season = self.request.query_params.get('season')
        week = self.request.query_params.get('week')
        status = self.request.query_params.get('status')
        is_marquee = self.request.query_params.get('is_marquee')
        college = self.request.query_params.get('college')

        if season:
            qs = qs.filter(season=season)
        if week:
            qs = qs.filter(week=week)
        if status:
            qs = qs.filter(status=status.upper())
        if is_marquee is not None:
            if is_marquee.lower() in ['true', '1']:
                qs = qs.filter(is_marquee=True)
            elif is_marquee.lower() in ['false', '0']:
                qs = qs.filter(is_marquee=False)
        if college:
            if college.isdigit():
                qs = qs.filter(
                    Q(home_team_id=college) |
                    Q(away_team_id=college)
                )
            else:
                qs = qs.filter(
                    Q(home_team__name__icontains=college) |
                    Q(home_team__abbreviation__iexact=college) |
                    Q(away_team__name__icontains=college) |
                    Q(away_team__abbreviation__iexact=college)
                )

        if not self.request.query_params.get('ordering'):
            status_order = Case(
                When(status=GameStatus.IN_PROGRESS, then=Value(0)),
                When(status=GameStatus.SCHEDULED, then=Value(1)),
                default=Value(2),
                output_field=IntegerField(),
            )
            qs = qs.annotate(status_order=status_order).order_by('status_order', 'game_date', 'date_time', 'id')

        return qs

    @action(detail=False, methods=['get'])
    def marquee(self, request):
        """Returns only featured/marquee College matchups."""
        marquee_games = self.get_queryset().filter(is_marquee=True)
        serializer = self.get_serializer(marquee_games, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def ticker(self, request):
        """
        Returns the 6 games closest to current date (Oct 29, 2026) for the ticker:
        1. Active games (IN_PROGRESS) displayed first.
        2. Upcoming scheduled games closest in chronological order.
        Limited to 6 games total.
        """
        import datetime
        current_date = datetime.date(2026, 10, 29)
        date_param = request.query_params.get('date')
        if date_param:
            try:
                current_date = datetime.date.fromisoformat(date_param)
            except ValueError:
                pass

        # 1. Currently active games
        active_games = list(
            self.get_queryset()
            .filter(status=GameStatus.IN_PROGRESS)
            .order_by('game_date', 'date_time', 'id')
        )

        # 2. Upcoming scheduled games on or after current_date
        remaining = 6 - len(active_games)
        scheduled_games = []
        if remaining > 0:
            scheduled_games = list(
                self.get_queryset()
                .filter(status=GameStatus.SCHEDULED, game_date__gte=current_date)
                .order_by('game_date', 'date_time', 'id')[:remaining]
            )

        ticker_games = (active_games + scheduled_games)[:6]
        serializer = self.get_serializer(ticker_games, many=True)
        return Response(serializer.data)

