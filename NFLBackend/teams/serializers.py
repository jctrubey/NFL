from rest_framework import serializers
from .models import NFLTeam, College


class NFLTeamSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    display_abbreviation = serializers.ReadOnlyField()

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
            'primary_color',
            'secondary_color',
            'logo_url',
        ]


class CollegeSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    display_abbreviation = serializers.ReadOnlyField()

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
            'primary_color',
            'secondary_color',
            'logo_url',
        ]

