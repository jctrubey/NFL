from django.contrib import admin
from .models import (
    Player,
    PhysicalMeasurement,
    CombineMetric,
    PassingStat,
    RushingStat,
    ReceivingStat,
    DefensiveStat,
)


class PhysicalMeasurementInline(admin.StackedInline):
    model = PhysicalMeasurement
    can_delete = False
    verbose_name_plural = 'Physical Measurements'


class CombineMetricInline(admin.StackedInline):
    model = CombineMetric
    can_delete = False
    verbose_name_plural = 'Combine / Athletic Metrics'


class PassingStatInline(admin.TabularInline):
    model = PassingStat
    extra = 0


class RushingStatInline(admin.TabularInline):
    model = RushingStat
    extra = 0


class ReceivingStatInline(admin.TabularInline):
    model = ReceivingStat
    extra = 0


class DefensiveStatInline(admin.TabularInline):
    model = DefensiveStat
    extra = 0


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'position',
        'player_type',
        'college',
        'nfl_team',
        'draft_year',
        'draft_round',
        'draft_pick'
    )
    list_filter = ('player_type', 'position', 'draft_year', 'nfl_team')
    search_fields = (
        'first_name',
        'last_name',
        'college__name',
        'college__abbreviation',
        'nfl_team__name',
        'nfl_team__abbreviation',
        'nfl_team__city'
    )
    inlines = [
        PhysicalMeasurementInline,
        CombineMetricInline,
        PassingStatInline,
        RushingStatInline,
        ReceivingStatInline,
        DefensiveStatInline,
    ]


@admin.register(PhysicalMeasurement)
class PhysicalMeasurementAdmin(admin.ModelAdmin):
    list_display = ('player', 'height_formatted', 'weight_lbs', 'arm_length_inches', 'hand_size_inches', 'wingspan_inches')
    search_fields = ('player__first_name', 'player__last_name')


@admin.register(CombineMetric)
class CombineMetricAdmin(admin.ModelAdmin):
    list_display = ('player', 'forty_yard_dash', 'ten_yard_split', 'three_cone_drill', 'vertical_jump_inches', 'broad_jump_formatted', 'bench_press_reps', 'ras_score')
    list_filter = ('player__position',)
    search_fields = ('player__first_name', 'player__last_name')


@admin.register(PassingStat)
class PassingStatAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'level', 'team_or_school', 'passing_yards', 'passing_tds', 'interceptions', 'passer_rating')
    list_filter = ('season', 'level')
    search_fields = ('player__first_name', 'player__last_name', 'team_or_school')


@admin.register(RushingStat)
class RushingStatAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'level', 'team_or_school', 'rushing_attempts', 'rushing_yards', 'rushing_tds', 'yards_after_contact')
    list_filter = ('season', 'level')
    search_fields = ('player__first_name', 'player__last_name', 'team_or_school')


@admin.register(ReceivingStat)
class ReceivingStatAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'level', 'team_or_school', 'receptions', 'receiving_yards', 'receiving_tds', 'yards_after_catch')
    list_filter = ('season', 'level')
    search_fields = ('player__first_name', 'player__last_name', 'team_or_school')


@admin.register(DefensiveStat)
class DefensiveStatAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'level', 'team_or_school', 'total_tackles', 'tackles_for_loss', 'sacks', 'interceptions')
    list_filter = ('season', 'level')
    search_fields = ('player__first_name', 'player__last_name', 'team_or_school')
