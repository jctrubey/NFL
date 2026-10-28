from rest_framework import serializers
from .models import (
    Player,
    PhysicalMeasurement,
    CombineMetric,
    PassingStat,
    RushingStat,
    ReceivingStat,
    DefensiveStat,
)


class PhysicalMeasurementSerializer(serializers.ModelSerializer):
    height_formatted = serializers.ReadOnlyField()

    class Meta:
        model = PhysicalMeasurement
        fields = [
            'id',
            'height_inches',
            'height_formatted',
            'weight_lbs',
            'arm_length_inches',
            'hand_size_inches',
            'wingspan_inches',
        ]


class CombineMetricSerializer(serializers.ModelSerializer):
    broad_jump_formatted = serializers.ReadOnlyField()

    class Meta:
        model = CombineMetric
        fields = [
            'id',
            'forty_yard_dash',
            'ten_yard_split',
            'twenty_yard_shuttle',
            'three_cone_drill',
            'vertical_jump_inches',
            'broad_jump_inches',
            'broad_jump_formatted',
            'bench_press_reps',
            'ras_score',
        ]


class PassingStatSerializer(serializers.ModelSerializer):
    completion_percentage = serializers.ReadOnlyField()

    class Meta:
        model = PassingStat
        fields = [
            'id',
            'season',
            'level',
            'team_or_school',
            'games_played',
            'games_started',
            'completions',
            'attempts',
            'completion_percentage',
            'passing_yards',
            'passing_tds',
            'interceptions',
            'sacks_taken',
            'sack_yards_lost',
            'passer_rating',
        ]


class RushingStatSerializer(serializers.ModelSerializer):
    yards_per_carry = serializers.ReadOnlyField()

    class Meta:
        model = RushingStat
        fields = [
            'id',
            'season',
            'level',
            'team_or_school',
            'games_played',
            'games_started',
            'rushing_attempts',
            'rushing_yards',
            'yards_per_carry',
            'rushing_tds',
            'yards_after_contact',
            'broken_tackles',
            'fumbles_lost',
            'longest_rush',
        ]


class ReceivingStatSerializer(serializers.ModelSerializer):
    catch_percentage = serializers.ReadOnlyField()
    yards_per_reception = serializers.ReadOnlyField()

    class Meta:
        model = ReceivingStat
        fields = [
            'id',
            'season',
            'level',
            'team_or_school',
            'games_played',
            'games_started',
            'targets',
            'receptions',
            'catch_percentage',
            'receiving_yards',
            'yards_per_reception',
            'receiving_tds',
            'yards_after_catch',
            'drops',
            'longest_reception',
        ]


class DefensiveStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = DefensiveStat
        fields = [
            'id',
            'season',
            'level',
            'team_or_school',
            'games_played',
            'games_started',
            'solo_tackles',
            'assisted_tackles',
            'total_tackles',
            'tackles_for_loss',
            'sacks',
            'quarterback_hits',
            'interceptions',
            'interception_yards',
            'interception_tds',
            'pass_breakups',
            'forced_fumbles',
            'fumble_recoveries',
        ]


class PlayerListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for fast table rendering and player search.
    Outputs abbreviated team and college identifiers for compact display.
    """
    full_name = serializers.ReadOnlyField()
    college = serializers.SerializerMethodField()
    college_full = serializers.SerializerMethodField()
    nfl_team = serializers.SerializerMethodField()
    nfl_team_full = serializers.SerializerMethodField()
    measurements = PhysicalMeasurementSerializer(read_only=True)
    combine_metrics = CombineMetricSerializer(read_only=True)

    class Meta:
        model = Player
        fields = [
            'id',
            'full_name',
            'first_name',
            'last_name',
            'position',
            'player_type',
            'college',
            'college_full',
            'nfl_team',
            'nfl_team_full',
            'jersey_number',
            'draft_year',
            'draft_round',
            'draft_pick',
            'consensus_draft_projection',
            'headshot_url',
            'measurements',
            'combine_metrics',
        ]

    def get_college(self, obj):
        return obj.college.display_abbreviation if obj.college else ''

    def get_college_full(self, obj):
        return obj.college.full_name if obj.college else ''

    def get_nfl_team(self, obj):
        if obj.nfl_team:
            return obj.nfl_team.abbreviation
        if obj.player_type == 'FREE_AGENT':
            return 'FA'
        return ''

    def get_nfl_team_full(self, obj):
        if obj.nfl_team:
            return obj.nfl_team.full_name
        if obj.player_type == 'FREE_AGENT':
            return 'Free Agent'
        return ''


class PlayerDetailSerializer(serializers.ModelSerializer):
    """
    Comprehensive serializer for detailed player profile pages and D3 visualizations.
    """
    full_name = serializers.ReadOnlyField()
    college = serializers.SerializerMethodField()
    college_full = serializers.SerializerMethodField()
    nfl_team = serializers.SerializerMethodField()
    nfl_team_full = serializers.SerializerMethodField()
    measurements = PhysicalMeasurementSerializer(read_only=True)
    combine_metrics = CombineMetricSerializer(read_only=True)
    passing_stats = PassingStatSerializer(source='passingstat_set', many=True, read_only=True)
    rushing_stats = RushingStatSerializer(source='rushingstat_set', many=True, read_only=True)
    receiving_stats = ReceivingStatSerializer(source='receivingstat_set', many=True, read_only=True)
    defensive_stats = DefensiveStatSerializer(source='defensivestat_set', many=True, read_only=True)

    class Meta:
        model = Player
        fields = [
            'id',
            'full_name',
            'first_name',
            'last_name',
            'position',
            'player_type',
            'college',
            'college_full',
            'nfl_team',
            'nfl_team_full',
            'jersey_number',
            'birth_date',
            'draft_year',
            'draft_round',
            'draft_pick',
            'consensus_draft_projection',
            'headshot_url',
            'measurements',
            'combine_metrics',
            'passing_stats',
            'rushing_stats',
            'receiving_stats',
            'defensive_stats',
        ]

    def get_college(self, obj):
        return obj.college.display_abbreviation if obj.college else ''

    def get_college_full(self, obj):
        return obj.college.full_name if obj.college else ''

    def get_nfl_team(self, obj):
        if obj.nfl_team:
            return obj.nfl_team.abbreviation
        if obj.player_type == 'FREE_AGENT':
            return 'FA'
        return ''

    def get_nfl_team_full(self, obj):
        if obj.nfl_team:
            return obj.nfl_team.full_name
        if obj.player_type == 'FREE_AGENT':
            return 'Free Agent'
        return ''

