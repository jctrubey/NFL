from rest_framework import serializers
from .models import NFLTeam, College


class NFLTeamSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    display_abbreviation = serializers.ReadOnlyField()
    record = serializers.ReadOnlyField()
    win_percentage = serializers.ReadOnlyField()
    win_percentage_display = serializers.ReadOnlyField()

    class Meta:
        model = NFLTeam
        fields = [
            'abbreviation',
            'city',
            'name',
            'full_name',
            'display_abbreviation',
            'conference',
            'division',
            'wins',
            'losses',
            'ties',
            'record',
            'win_percentage',
            'win_percentage_display',
            'primary_color',
            'secondary_color',
            'logo_url',
            'stadium',
            'head_coach',
            'general_manager',
        ]


class CollegeSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    display_abbreviation = serializers.ReadOnlyField()
    rank_display = serializers.ReadOnlyField()
    record = serializers.ReadOnlyField()
    conference_record = serializers.ReadOnlyField()

    class Meta:
        model = College
        fields = [
            'id',
            'name',
            'abbreviation',
            'display_abbreviation',
            'mascot',
            'full_name',
            'conference',
            'division',
            'rank',
            'rank_display',
            'wins',
            'losses',
            'record',
            'conference_wins',
            'conference_losses',
            'conference_record',
            'primary_color',
            'secondary_color',
            'logo_url',
            'stadium',
            'head_coach',
        ]
