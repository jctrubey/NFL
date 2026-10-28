from django.db import models


class Position(models.TextChoices):
    # Offense
    QB = 'QB', 'Quarterback'
    RB = 'RB', 'Running Back'
    FB = 'FB', 'Fullback'
    WR = 'WR', 'Wide Receiver'
    TE = 'TE', 'Tight End'
    OT = 'OT', 'Offensive Tackle'
    OG = 'OG', 'Offensive Guard'
    C = 'C', 'Center'
    # Defense
    EDGE = 'EDGE', 'Edge Rusher'
    DT = 'DT', 'Defensive Tackle'
    LB = 'LB', 'Linebacker'
    CB = 'CB', 'Cornerback'
    S = 'S', 'Safety'
    # Special Teams
    K = 'K', 'Kicker'
    P = 'P', 'Punter'
    LS = 'LS', 'Long Snapper'


class PlayerType(models.TextChoices):
    COLLEGE_PROSPECT = 'COLLEGE_PROSPECT', 'College Prospect'
    NFL_PLAYER = 'NFL_PLAYER', 'Active NFL Player'
    FREE_AGENT = 'FREE_AGENT', 'Free Agent'
    RETIRED = 'RETIRED', 'Retired'


class CompetitionLevel(models.TextChoices):
    COLLEGE = 'COLLEGE', 'College'
    NFL = 'NFL', 'NFL'


class Player(models.Model):
    """
    Core player entity representing both college prospects and NFL veterans.
    """
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    position = models.CharField(max_length=10, choices=Position.choices)
    player_type = models.CharField(
        max_length=20,
        choices=PlayerType.choices,
        default=PlayerType.COLLEGE_PROSPECT,
        db_index=True
    )
    college = models.ForeignKey(
        'teams.College',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='players',
        help_text="College program / alma mater"
    )
    nfl_team = models.ForeignKey(
        'teams.NFLTeam',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='players',
        help_text="Associated NFL franchise"
    )
    jersey_number = models.PositiveSmallIntegerField(null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    
    # Draft metadata
    draft_year = models.PositiveSmallIntegerField(null=True, blank=True, db_index=True)
    draft_round = models.PositiveSmallIntegerField(null=True, blank=True)
    draft_pick = models.PositiveSmallIntegerField(null=True, blank=True)
    consensus_draft_projection = models.CharField(
        max_length=50,
        blank=True,
        help_text="e.g. 'Round 1 (Pick 1-5)', 'Day 2', 'Late Round'"
    )

    headshot_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']
        indexes = [
            models.Index(fields=['player_type', 'position']),
            models.Index(fields=['draft_year']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.position})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def is_prospect(self):
        return self.player_type == PlayerType.COLLEGE_PROSPECT


class PhysicalMeasurement(models.Model):
    """
    Physical body measurements (height, weight, hand size, arm length, wingspan).
    """
    player = models.OneToOneField(
        Player,
        on_delete=models.CASCADE,
        related_name='measurements'
    )
    height_inches = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Total height in inches (e.g. 74.25 for 6'2.25\")"
    )
    weight_lbs = models.PositiveSmallIntegerField(null=True, blank=True)
    arm_length_inches = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    hand_size_inches = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    wingspan_inches = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"Measurements for {self.player}"

    @property
    def height_formatted(self):
        """Returns height in conventional feet'inches format (e.g., 6'2\")."""
        if self.height_inches is None:
            return None
        feet = int(self.height_inches // 12)
        inches = float(self.height_inches % 12)
        if inches.is_integer():
            return f"{feet}'{int(inches)}\""
        return f"{feet}'{inches:.2f}\""


class CombineMetric(models.Model):
    """
    Athletic testing metrics recorded at the NFL Combine or Pro Day.
    Ideal for D3 radar charts and Relative Athletic Score (RAS) comparisons.
    """
    player = models.OneToOneField(
        Player,
        on_delete=models.CASCADE,
        related_name='combine_metrics'
    )
    forty_yard_dash = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    ten_yard_split = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    twenty_yard_shuttle = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    three_cone_drill = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    vertical_jump_inches = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    broad_jump_inches = models.PositiveSmallIntegerField(null=True, blank=True, help_text="Broad jump in inches (e.g. 124 for 10'4\")")
    bench_press_reps = models.PositiveSmallIntegerField(null=True, blank=True, help_text="Number of 225-lb reps")
    ras_score = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Relative Athletic Score (0.00 to 10.00)"
    )

    def __str__(self):
        return f"Combine Metrics for {self.player}"

    @property
    def broad_jump_formatted(self):
        """Returns broad jump in feet and inches (e.g., 10'4\")."""
        if self.broad_jump_inches is None:
            return None
        feet = self.broad_jump_inches // 12
        inches = self.broad_jump_inches % 12
        return f"{feet}'{inches}\""


# ==========================================
# Performance Statistics Models (Per Season)
# ==========================================

class BaseSeasonStat(models.Model):
    """
    Abstract base model shared across all seasonal performance stat tables.
    """
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    season = models.PositiveSmallIntegerField(db_index=True)
    level = models.CharField(
        max_length=10,
        choices=CompetitionLevel.choices,
        default=CompetitionLevel.NFL,
        db_index=True
    )
    team_or_school = models.CharField(max_length=100, help_text="e.g. 'Ohio State' (College) or 'Bears' (NFL)")
    games_played = models.PositiveSmallIntegerField(default=0)
    games_started = models.PositiveSmallIntegerField(default=0)

    class Meta:
        abstract = True


class PassingStat(BaseSeasonStat):
    """
    Seasonal passing statistics for quarterbacks.
    """
    completions = models.PositiveIntegerField(default=0)
    attempts = models.PositiveIntegerField(default=0)
    passing_yards = models.IntegerField(default=0)
    passing_tds = models.PositiveSmallIntegerField(default=0)
    interceptions = models.PositiveSmallIntegerField(default=0)
    sacks_taken = models.PositiveSmallIntegerField(default=0)
    sack_yards_lost = models.PositiveIntegerField(default=0)
    passer_rating = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)

    class Meta:
        unique_together = ('player', 'season', 'level')
        ordering = ['-season']

    def __str__(self):
        return f"{self.player} ({self.season} {self.level} Passing)"

    @property
    def completion_percentage(self):
        if self.attempts == 0:
            return 0.0
        return round((self.completions / self.attempts) * 100, 2)


class RushingStat(BaseSeasonStat):
    """
    Seasonal rushing statistics.
    """
    rushing_attempts = models.PositiveIntegerField(default=0)
    rushing_yards = models.IntegerField(default=0)
    rushing_tds = models.PositiveSmallIntegerField(default=0)
    yards_after_contact = models.IntegerField(default=0, help_text="Advanced tackle-breaking metric")
    broken_tackles = models.PositiveSmallIntegerField(default=0)
    fumbles_lost = models.PositiveSmallIntegerField(default=0)
    longest_rush = models.IntegerField(default=0)

    class Meta:
        unique_together = ('player', 'season', 'level')
        ordering = ['-season']

    def __str__(self):
        return f"{self.player} ({self.season} {self.level} Rushing)"

    @property
    def yards_per_carry(self):
        if self.rushing_attempts == 0:
            return 0.0
        return round(self.rushing_yards / self.rushing_attempts, 2)


class ReceivingStat(BaseSeasonStat):
    """
    Seasonal receiving statistics.
    """
    targets = models.PositiveIntegerField(default=0)
    receptions = models.PositiveIntegerField(default=0)
    receiving_yards = models.IntegerField(default=0)
    receiving_tds = models.PositiveSmallIntegerField(default=0)
    yards_after_catch = models.IntegerField(default=0, help_text="YAC metric for advanced visualizations")
    drops = models.PositiveSmallIntegerField(default=0)
    longest_reception = models.IntegerField(default=0)

    class Meta:
        unique_together = ('player', 'season', 'level')
        ordering = ['-season']

    def __str__(self):
        return f"{self.player} ({self.season} {self.level} Receiving)"

    @property
    def catch_percentage(self):
        if self.targets == 0:
            return 0.0
        return round((self.receptions / self.targets) * 100, 2)

    @property
    def yards_per_reception(self):
        if self.receptions == 0:
            return 0.0
        return round(self.receiving_yards / self.receptions, 2)


class DefensiveStat(BaseSeasonStat):
    """
    Seasonal defensive statistics.
    """
    solo_tackles = models.PositiveSmallIntegerField(default=0)
    assisted_tackles = models.PositiveSmallIntegerField(default=0)
    total_tackles = models.PositiveSmallIntegerField(default=0)
    tackles_for_loss = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)
    sacks = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)
    quarterback_hits = models.PositiveSmallIntegerField(default=0)
    interceptions = models.PositiveSmallIntegerField(default=0)
    interception_yards = models.IntegerField(default=0)
    interception_tds = models.PositiveSmallIntegerField(default=0)
    pass_breakups = models.PositiveSmallIntegerField(default=0)
    forced_fumbles = models.PositiveSmallIntegerField(default=0)
    fumble_recoveries = models.PositiveSmallIntegerField(default=0)

    class Meta:
        unique_together = ('player', 'season', 'level')
        ordering = ['-season']

    def __str__(self):
        return f"{self.player} ({self.season} {self.level} Defense)"
