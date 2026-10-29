from django.contrib import admin
from .models import NFLTeam, College


@admin.register(NFLTeam)
class NFLTeamAdmin(admin.ModelAdmin):
    list_display = ('abbreviation', 'full_name', 'conference', 'division', 'record', 'win_percentage_display')
    list_filter = ('conference', 'division')
    search_fields = ('abbreviation', 'city', 'name')
    ordering = ('conference', 'division', 'name')


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('rank_display', 'name', 'display_abbreviation', 'mascot', 'conference', 'record', 'conference_record')
    list_filter = ('conference', 'division')
    search_fields = ('name', 'abbreviation', 'mascot')
    ordering = ('rank', 'name')
