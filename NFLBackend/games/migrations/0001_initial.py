import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('teams', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='NFLGame',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('season', models.PositiveSmallIntegerField(default=2026, help_text='Championship/football season year (e.g. 2026)')),
                ('week', models.PositiveSmallIntegerField(default=1, help_text='Week number (e.g. 1-18 for NFL, 1-15 for College)')),
                ('season_type', models.CharField(choices=[('PRE', 'Preseason'), ('REGULAR', 'Regular Season'), ('WILDCARD', 'Wild Card Weekend'), ('DIVISIONAL', 'Divisional Playoff'), ('CONF_CHAMP', 'Conference Championship'), ('SUPER_BOWL', 'Super Bowl'), ('PRO_BOWL', 'Pro Bowl Games')], db_index=True, default='REGULAR', help_text='NFL schedule stage (e.g. Regular Season, Wild Card, Divisional, Conference Champ, Super Bowl)', max_length=25)),
                ('game_date', models.DateField(help_text='Date of kickoff (e.g. 2026-11-01)')),
                ('game_time', models.CharField(help_text="Display time string (e.g. 'Sun 4:25 PM', 'Sat 12:00 PM', 'Mon 8:15 PM')", max_length=25)),
                ('date_time', models.DateTimeField(blank=True, help_text='Exact kickoff timestamp for chronological sorting', null=True)),
                ('status', models.CharField(choices=[('SCHEDULED', 'Scheduled'), ('IN_PROGRESS', 'In Progress'), ('FINAL', 'Final'), ('POSTPONED', 'Postponed'), ('CANCELED', 'Canceled')], db_index=True, default='SCHEDULED', max_length=15)),
                ('stadium', models.CharField(blank=True, help_text="Venue / stadium name (e.g. 'Lincoln Financial Field')", max_length=100)),
                ('tv_network', models.CharField(blank=True, help_text='Broadcast network (e.g. CBS, FOX, NBC, ESPN, ABC, Prime)', max_length=25)),
                ('overview', models.CharField(blank=True, help_text="Matchup headline / overview (including prospect focus, e.g. 'Jeremiah Smith vs elite secondary')", max_length=255)),
                ('is_marquee', models.BooleanField(db_index=True, default=False, help_text='Highlight in top marquee matchup bar and featured widgets')),
                ('home_score', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_score', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_passing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_passing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_rushing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_rushing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_total_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_total_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_turnovers', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_turnovers', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_first_downs', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_first_downs', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_possession_time', models.CharField(blank=True, max_length=10)),
                ('away_possession_time', models.CharField(blank=True, max_length=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('away_team', models.ForeignKey(help_text='Visiting franchise', on_delete=django.db.models.deletion.CASCADE, related_name='away_games', to='teams.nflteam')),
                ('home_team', models.ForeignKey(help_text='Home franchise', on_delete=django.db.models.deletion.CASCADE, related_name='home_games', to='teams.nflteam')),
            ],
            options={
                'verbose_name': 'NFL Game',
                'verbose_name_plural': 'NFL Games',
                'ordering': ['game_date', 'date_time', 'id'],
            },
        ),
        migrations.CreateModel(
            name='CollegeGame',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('season', models.PositiveSmallIntegerField(default=2026, help_text='Championship/football season year (e.g. 2026)')),
                ('week', models.PositiveSmallIntegerField(default=1, help_text='Week number (e.g. 1-18 for NFL, 1-15 for College)')),
                ('season_type', models.CharField(choices=[('REGULAR', 'Regular Season'), ('CONF_CHAMP', 'Conference Championship'), ('BOWL', 'Bowl Game'), ('CFP_FIRST_ROUND', 'CFP First Round'), ('CFP_QUARTER', 'CFP Quarterfinal'), ('CFP_SEMI', 'CFP Semifinal'), ('NATIONAL_CHAMP', 'National Championship')], db_index=True, default='REGULAR', help_text='College schedule stage (e.g. Regular Season, Bowl, CFP First Round)', max_length=25)),
                ('game_date', models.DateField(help_text='Date of kickoff (e.g. 2026-11-01)')),
                ('game_time', models.CharField(help_text="Display time string (e.g. 'Sun 4:25 PM', 'Sat 12:00 PM', 'Mon 8:15 PM')", max_length=25)),
                ('date_time', models.DateTimeField(blank=True, help_text='Exact kickoff timestamp for chronological sorting', null=True)),
                ('status', models.CharField(choices=[('SCHEDULED', 'Scheduled'), ('IN_PROGRESS', 'In Progress'), ('FINAL', 'Final'), ('POSTPONED', 'Postponed'), ('CANCELED', 'Canceled')], db_index=True, default='SCHEDULED', max_length=15)),
                ('stadium', models.CharField(blank=True, help_text="Venue / stadium name (e.g. 'Lincoln Financial Field')", max_length=100)),
                ('tv_network', models.CharField(blank=True, help_text='Broadcast network (e.g. CBS, FOX, NBC, ESPN, ABC, Prime)', max_length=25)),
                ('overview', models.CharField(blank=True, help_text="Matchup headline / overview (including prospect focus, e.g. 'Jeremiah Smith vs elite secondary')", max_length=255)),
                ('is_marquee', models.BooleanField(db_index=True, default=False, help_text='Highlight in top marquee matchup bar and featured widgets')),
                ('home_rank', models.PositiveSmallIntegerField(blank=True, help_text='AP/CFP Top 25 ranking at kickoff (e.g. 1 for #1)', null=True)),
                ('away_rank', models.PositiveSmallIntegerField(blank=True, help_text='AP/CFP Top 25 ranking at kickoff (e.g. 4 for #4)', null=True)),
                ('home_score', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_score', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_passing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_passing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_rushing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_rushing_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_total_yards', models.SmallIntegerField(blank=True, null=True)),
                ('away_total_yards', models.SmallIntegerField(blank=True, null=True)),
                ('home_turnovers', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_turnovers', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_first_downs', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('away_first_downs', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('home_possession_time', models.CharField(blank=True, max_length=10)),
                ('away_possession_time', models.CharField(blank=True, max_length=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('away_team', models.ForeignKey(help_text='Visiting college program', on_delete=django.db.models.deletion.CASCADE, related_name='away_games', to='teams.college')),
                ('home_team', models.ForeignKey(help_text='Home college program', on_delete=django.db.models.deletion.CASCADE, related_name='home_games', to='teams.college')),
            ],
            options={
                'verbose_name': 'College Game',
                'verbose_name_plural': 'College Games',
                'ordering': ['game_date', 'date_time', 'id'],
            },
        ),
        migrations.AddIndex(
            model_name='nflgame',
            index=models.Index(fields=['season', 'season_type'], name='games_nflga_season_b25ab9_idx'),
        ),
        migrations.AddIndex(
            model_name='nflgame',
            index=models.Index(fields=['season', 'week'], name='games_nflga_season_9c0b78_idx'),
        ),
        migrations.AddIndex(
            model_name='nflgame',
            index=models.Index(fields=['game_date'], name='games_nflga_game_da_4794ea_idx'),
        ),
        migrations.AddIndex(
            model_name='nflgame',
            index=models.Index(fields=['is_marquee'], name='games_nflga_is_marq_8299fe_idx'),
        ),
        migrations.AddIndex(
            model_name='collegegame',
            index=models.Index(fields=['season', 'season_type'], name='games_colle_season_689123_idx'),
        ),
        migrations.AddIndex(
            model_name='collegegame',
            index=models.Index(fields=['season', 'week'], name='games_colle_season_64d603_idx'),
        ),
        migrations.AddIndex(
            model_name='collegegame',
            index=models.Index(fields=['game_date'], name='games_colle_game_da_3e2e0e_idx'),
        ),
        migrations.AddIndex(
            model_name='collegegame',
            index=models.Index(fields=['is_marquee'], name='games_colle_is_marq_b58b4d_idx'),
        ),
    ]
