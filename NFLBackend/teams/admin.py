from django.contrib import admin
from .models import NFLTeam, College


@admin.register(NFLTeam)
class NFLTeamAdmin(admin.ModelAdmin):
    list_display = ('abbreviation', 'full_name', 'conference', 'division', 'primary_color', 'secondary_color')
    list_filter = ('conference', 'division')
    search_fields = ('abbreviation', 'city', 'name')


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_abbreviation', 'mascot', 'conference')
    list_filter = ('conference',)
    search_fields = ('name', 'abbreviation', 'mascot')

