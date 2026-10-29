from django.contrib import admin
from .models import NFLGame, CollegeGame


@admin.register(NFLGame)
class NFLGameAdmin(admin.ModelAdmin):
    list_display = (
        'matchup',
        'season',
        'week',
        'game_date',
        'game_time',
        'status',
        'home_score',
        'away_score',
        'is_marquee',
    )
    list_filter = ('season', 'week', 'status', 'is_marquee', 'tv_network')
    search_fields = (
        'home_team__abbreviation',
        'home_team__name',
        'home_team__city',
        'away_team__abbreviation',
        'away_team__name',
        'away_team__city',
        'overview',
        'stadium',
    )
    ordering = ('-game_date', '-date_time')


@admin.register(CollegeGame)
class CollegeGameAdmin(admin.ModelAdmin):
    list_display = (
        'matchup',
        'season',
        'week',
        'game_date',
        'game_time',
        'status',
        'home_score',
        'away_score',
        'is_marquee',
    )
    list_filter = ('season', 'week', 'status', 'is_marquee', 'tv_network')
    search_fields = (
        'home_team__name',
        'home_team__abbreviation',
        'away_team__name',
        'away_team__abbreviation',
        'overview',
        'stadium',
    )
    ordering = ('-game_date', '-date_time')

