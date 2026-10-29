from rest_framework import viewsets, filters
from django.db.models import Q
from .models import Article
from .serializers import ArticleSerializer


class ArticleViewSet(viewsets.ModelViewSet):
    """
    API endpoint for viewing and managing articles, deep dives,
    and visualizations. Supports filtering by linked team, player, or college.
    """
    queryset = Article.objects.select_related('nfl_team', 'college', 'player').all()
    serializer_class = ArticleSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        'title',
        'summary',
        'category',
        'nfl_team__name',
        'nfl_team__city',
        'nfl_team__abbreviation',
        'player__first_name',
        'player__last_name',
        'college__name',
    ]
    ordering_fields = ['published_date', 'id']
    ordering = ['-published_date', '-id']

    def get_queryset(self):
        qs = super().get_queryset()
        team = self.request.query_params.get('team')
        player = self.request.query_params.get('player')
        college = self.request.query_params.get('college')

        if team:
            qs = qs.filter(nfl_team__abbreviation__iexact=team)
        if player:
            qs = qs.filter(player_id=player)
        if college:
            qs = qs.filter(
                Q(college_id=college) |
                Q(college__name__icontains=college) |
                Q(college__abbreviation__iexact=college)
            )
        return qs

