from rest_framework import serializers
from .models import NFLGame, CollegeGame
from teams.serializers import NFLTeamSerializer, CollegeSerializer


class NFLGameSerializer(serializers.ModelSerializer):
    matchup = serializers.ReadOnlyField()
    is_final = serializers.ReadOnlyField()
    is_live = serializers.ReadOnlyField()
    home_team_detail = NFLTeamSerializer(source='home_team', read_only=True)
    away_team_detail = NFLTeamSerializer(source='away_team', read_only=True)

    class Meta:
        model = NFLGame
        fields = [
            'id',
            'season',
            'week',
            'season_type',
            'game_date',
            'game_time',
            'date_time',
            'status',
            'is_final',
            'is_live',
            'stadium',
            'tv_network',
            'overview',
            'is_marquee',
            'home_team',
            'away_team',
            'home_team_detail',
            'away_team_detail',
            'matchup',
            # Post-game team stats
            'home_score',
            'away_score',
            'home_passing_yards',
            'away_passing_yards',
            'home_rushing_yards',
            'away_rushing_yards',
            'home_total_yards',
            'away_total_yards',
            'home_turnovers',
            'away_turnovers',
            'home_first_downs',
            'away_first_downs',
            'home_possession_time',
            'away_possession_time',
            'created_at',
            'updated_at',
        ]


class CollegeGameSerializer(serializers.ModelSerializer):
    matchup = serializers.ReadOnlyField()
    is_final = serializers.ReadOnlyField()
    is_live = serializers.ReadOnlyField()
    home_team_detail = CollegeSerializer(source='home_team', read_only=True)
    away_team_detail = CollegeSerializer(source='away_team', read_only=True)

    class Meta:
        model = CollegeGame
        fields = [
            'id',
            'season',
            'week',
            'season_type',
            'game_date',
            'game_time',
            'date_time',
            'status',
            'is_final',
            'is_live',
            'stadium',
            'tv_network',
            'overview',
            'is_marquee',
            'home_team',
            'away_team',
            'home_rank',
            'away_rank',
            'home_team_detail',
            'away_team_detail',
            'matchup',
            # Post-game team stats
            'home_score',
            'away_score',
            'home_passing_yards',
            'away_passing_yards',
            'home_rushing_yards',
            'away_rushing_yards',
            'home_total_yards',
            'away_total_yards',
            'home_turnovers',
            'away_turnovers',
            'home_first_downs',
            'away_first_downs',
            'home_possession_time',
            'away_possession_time',
            'created_at',
            'updated_at',
        ]

