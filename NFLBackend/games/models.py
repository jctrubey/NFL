from django.db import models


class GameStatus(models.TextChoices):
    SCHEDULED = 'SCHEDULED', 'Scheduled'
    IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
    FINAL = 'FINAL', 'Final'
    POSTPONED = 'POSTPONED', 'Postponed'
    CANCELED = 'CANCELED', 'Canceled'


class NFLSeasonType(models.TextChoices):
    PRE = 'PRE', 'Preseason'
    REGULAR = 'REGULAR', 'Regular Season'
    WILDCARD = 'WILDCARD', 'Wild Card Weekend'
    DIVISIONAL = 'DIVISIONAL', 'Divisional Playoff'
    CONF_CHAMP = 'CONF_CHAMP', 'Conference Championship'
    SUPER_BOWL = 'SUPER_BOWL', 'Super Bowl'
    PRO_BOWL = 'PRO_BOWL', 'Pro Bowl Games'


class CollegeSeasonType(models.TextChoices):
    REGULAR = 'REGULAR', 'Regular Season'
    CONF_CHAMP = 'CONF_CHAMP', 'Conference Championship'
    BOWL = 'BOWL', 'Bowl Game'
    CFP_FIRST_ROUND = 'CFP_FIRST_ROUND', 'CFP First Round'
    CFP_QUARTER = 'CFP_QUARTER', 'CFP Quarterfinal'
    CFP_SEMI = 'CFP_SEMI', 'CFP Semifinal'
    NATIONAL_CHAMP = 'NATIONAL_CHAMP', 'National Championship'


class BaseGame(models.Model):
    """
    Abstract base model containing common scheduling, broadcast,
    editorial overview, and overall post-game team statistics.
    """
    season = models.PositiveSmallIntegerField(
        default=2026,
        help_text="Championship/football season year (e.g. 2026)"
    )
    week = models.PositiveSmallIntegerField(
        default=1,
        help_text="Week number (e.g. 1-18 for NFL, 1-15 for College)"
    )
    game_date = models.DateField(
        help_text="Date of kickoff (e.g. 2026-11-01)"
    )
    game_time = models.CharField(
        max_length=25,
        help_text="Display time string (e.g. 'Sun 4:25 PM', 'Sat 12:00 PM', 'Mon 8:15 PM')"
    )
    date_time = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Exact kickoff timestamp for chronological sorting"
    )
    status = models.CharField(
        max_length=15,
        choices=GameStatus.choices,
        default=GameStatus.SCHEDULED,
        db_index=True
    )
    stadium = models.CharField(
        max_length=100,
        blank=True,
        help_text="Venue / stadium name (e.g. 'Lincoln Financial Field')"
    )
    tv_network = models.CharField(
        max_length=25,
        blank=True,
        help_text="Broadcast network (e.g. CBS, FOX, NBC, ESPN, ABC, Prime)"
    )

    # Editorial overview & ticker display (used for narratives, headlines, and prospect focus notes)
    overview = models.CharField(
        max_length=255,
        blank=True,
        help_text="Matchup headline / overview (including prospect focus, e.g. 'Jeremiah Smith vs elite secondary')"
    )
    is_marquee = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Highlight in top marquee matchup bar and featured widgets"
    )

    # Post-game overall team stats (filled after game is played)
    home_score = models.PositiveSmallIntegerField(null=True, blank=True)
    away_score = models.PositiveSmallIntegerField(null=True, blank=True)

    # Passing Yards
    home_passing_yards = models.SmallIntegerField(null=True, blank=True)
    away_passing_yards = models.SmallIntegerField(null=True, blank=True)

    # Rushing Yards
    home_rushing_yards = models.SmallIntegerField(null=True, blank=True)
    away_rushing_yards = models.SmallIntegerField(null=True, blank=True)

    # Total Yards
    home_total_yards = models.SmallIntegerField(null=True, blank=True)
    away_total_yards = models.SmallIntegerField(null=True, blank=True)

    # Turnovers
    home_turnovers = models.PositiveSmallIntegerField(null=True, blank=True)
    away_turnovers = models.PositiveSmallIntegerField(null=True, blank=True)

    # First Downs
    home_first_downs = models.PositiveSmallIntegerField(null=True, blank=True)
    away_first_downs = models.PositiveSmallIntegerField(null=True, blank=True)

    # Possession Time (e.g. '31:45')
    home_possession_time = models.CharField(max_length=10, blank=True)
    away_possession_time = models.CharField(max_length=10, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    @property
    def is_final(self):
        return self.status == GameStatus.FINAL

    @property
    def is_live(self):
        return self.status == GameStatus.IN_PROGRESS


class NFLGame(BaseGame):
    """
    Represents an NFL matchup between two NFL franchises.
    """
    season_type = models.CharField(
        max_length=25,
        choices=NFLSeasonType.choices,
        default=NFLSeasonType.REGULAR,
        db_index=True,
        help_text="NFL schedule stage (e.g. Regular Season, Wild Card, Divisional, Conference Champ, Super Bowl)"
    )
    home_team = models.ForeignKey(
        'teams.NFLTeam',
        related_name='home_games',
        on_delete=models.CASCADE,
        help_text="Home franchise"
    )
    away_team = models.ForeignKey(
        'teams.NFLTeam',
        related_name='away_games',
        on_delete=models.CASCADE,
        help_text="Visiting franchise"
    )

    class Meta:
        verbose_name = "NFL Game"
        verbose_name_plural = "NFL Games"
        ordering = ['game_date', 'date_time', 'id']
        indexes = [
            models.Index(fields=['season', 'season_type']),
            models.Index(fields=['season', 'week']),
            models.Index(fields=['game_date']),
            models.Index(fields=['is_marquee']),
        ]

    def __str__(self):
        return f"{self.matchup} ({self.game_date})"

    @property
    def matchup(self):
        return f"{self.away_team.abbreviation} @ {self.home_team.abbreviation}"

    @property
    def winner(self):
        if not self.is_final or self.home_score is None or self.away_score is None:
            return None
        if self.home_score > self.away_score:
            return self.home_team
        elif self.away_score > self.home_score:
            return self.away_team
        return None  # Tie game


class CollegeGame(BaseGame):
    """
    Represents a College Football matchup between two collegiate programs.
    Includes top-25 rankings and uses the overview field for prospect focus.
    """
    season_type = models.CharField(
        max_length=25,
        choices=CollegeSeasonType.choices,
        default=CollegeSeasonType.REGULAR,
        db_index=True,
        help_text="College schedule stage (e.g. Regular Season, Bowl, CFP First Round)"
    )
    home_team = models.ForeignKey(
        'teams.College',
        related_name='home_games',
        on_delete=models.CASCADE,
        help_text="Home college program"
    )
    away_team = models.ForeignKey(
        'teams.College',
        related_name='away_games',
        on_delete=models.CASCADE,
        help_text="Visiting college program"
    )
    home_rank = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        help_text="AP/CFP Top 25 ranking at kickoff (e.g. 1 for #1)"
    )
    away_rank = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        help_text="AP/CFP Top 25 ranking at kickoff (e.g. 4 for #4)"
    )

    class Meta:
        verbose_name = "College Game"
        verbose_name_plural = "College Games"
        ordering = ['game_date', 'date_time', 'id']
        indexes = [
            models.Index(fields=['season', 'season_type']),
            models.Index(fields=['season', 'week']),
            models.Index(fields=['game_date']),
            models.Index(fields=['is_marquee']),
        ]

    def __str__(self):
        return f"{self.matchup} ({self.game_date})"

    @property
    def matchup(self):
        away_rank_str = f"#{self.away_rank} " if self.away_rank else ""
        home_rank_str = f"#{self.home_rank} " if self.home_rank else ""
        return f"{away_rank_str}{self.away_team.display_abbreviation} @ {home_rank_str}{self.home_team.display_abbreviation}"

    @property
    def winner(self):
        if not self.is_final or self.home_score is None or self.away_score is None:
            return None
        if self.home_score > self.away_score:
            return self.home_team
        elif self.away_score > self.home_score:
            return self.away_team
        return None
