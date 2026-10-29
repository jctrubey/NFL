from rest_framework import serializers
from .models import Article
from teams.serializers import NFLTeamSerializer, CollegeSerializer
from players.serializers import PlayerListSerializer


class ArticleSerializer(serializers.ModelSerializer):
    nfl_team_detail = NFLTeamSerializer(source='nfl_team', read_only=True)
    college_detail = CollegeSerializer(source='college', read_only=True)
    player_detail = PlayerListSerializer(source='player', read_only=True)

    class Meta:
        model = Article
        fields = [
            'id',
            'title',
            'slug',
            'category',
            'badge_color',
            'published_date',
            'read_time',
            'summary',
            'content',
            'graphic_type',
            'call_to_action',
            'nfl_team',
            'college',
            'player',
            'nfl_team_detail',
            'college_detail',
            'player_detail',
            'created_at',
            'updated_at',
        ]

