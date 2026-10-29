from django.db import models


class NFLTeam(models.Model):
    """
    Represents an NFL franchise (32 teams).
    Primary key is standard 2-3 letter abbreviation (e.g. 'CHI', 'KC', 'BAL').
    """
    abbreviation = models.CharField(
        max_length=5,
        primary_key=True,
        help_text="Official NFL abbreviation (e.g. CHI, KC, BAL)"
    )
    city = models.CharField(max_length=50, blank=True, help_text="e.g. Chicago, Kansas City")
    name = models.CharField(max_length=50, help_text="Nickname / mascot, e.g. Bears, Chiefs")
    conference = models.CharField(max_length=10, blank=True, help_text="AFC or NFC")
    division = models.CharField(max_length=20, blank=True, help_text="e.g. NFC North, AFC West")
    primary_color = models.CharField(max_length=7, default="#000000", help_text="Hex code, e.g. #0B162A")
    secondary_color = models.CharField(max_length=7, default="#FFFFFF", help_text="Hex code, e.g. #C83803")
    logo_url = models.URLField(blank=True)

    # Current Season Record
    wins = models.PositiveSmallIntegerField(default=0, help_text="Current season wins")
    losses = models.PositiveSmallIntegerField(default=0, help_text="Current season losses")
    ties = models.PositiveSmallIntegerField(default=0, help_text="Current season ties")

    # Team Overview & Staff
    stadium = models.CharField(max_length=100, blank=True, help_text="Home venue, e.g. 'GEHA Field at Arrowhead Stadium'")
    head_coach = models.CharField(max_length=100, blank=True, help_text="e.g. 'Andy Reid'")
    general_manager = models.CharField(max_length=100, blank=True, help_text="e.g. 'Brett Veach'")

    class Meta:
        verbose_name = "NFL Team"
        verbose_name_plural = "NFL Teams"
        ordering = ['conference', 'division', 'name']

    def __str__(self):
        return f"{self.full_name} ({self.abbreviation})"

    @property
    def full_name(self):
        if self.city and self.name:
            if self.name.startswith(self.city):
                return self.name
            return f"{self.city} {self.name}".strip()
        return self.name or self.abbreviation

    @property
    def display_abbreviation(self):
        """Returns standard abbreviation, or full name if no abbreviation exists."""
        return self.abbreviation or self.full_name

    @property
    def record(self):
        """Returns standard W-L or W-L-T record string (e.g. '6-2' or '6-2-1')."""
        if self.ties > 0:
            return f"{self.wins}-{self.losses}-{self.ties}"
        return f"{self.wins}-{self.losses}"

    @property
    def win_percentage(self):
        """Calculates win percentage as a float (ties count as half a win)."""
        total = self.wins + self.losses + self.ties
        if total == 0:
            return 0.000
        return round((self.wins + 0.5 * self.ties) / total, 3)

    @property
    def win_percentage_display(self):
        """Returns standard baseball/football winning pct string, e.g. '.750' or '1.000'."""
        pct = self.win_percentage
        if pct >= 1.0:
            return "1.000"
        return f".{int(round(pct * 1000)):03d}"


class College(models.Model):
    """
    Represents a college or university athletic program.
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="School name, e.g. 'Colorado', 'USC', 'Ohio State'"
    )
    abbreviation = models.CharField(
        max_length=20,
        blank=True,
        help_text="Short identifier if recognized (e.g. 'CU', 'USC'). If none, same as name."
    )
    mascot = models.CharField(max_length=50, blank=True, help_text="e.g. 'Buffaloes', 'Trojans'")
    conference = models.CharField(max_length=50, blank=True, help_text="e.g. 'Big 12', 'Big Ten', 'SEC'")
    division = models.CharField(max_length=50, default="FBS", blank=True, help_text="Subdivision / Division, e.g. 'FBS'")
    rank = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        db_index=True,
        help_text="AP/CFP Top 25 ranking, if ranked (e.g. 1 for #1)"
    )
    primary_color = models.CharField(max_length=7, default="#000000", help_text="Hex color code")
    secondary_color = models.CharField(max_length=7, default="#FFFFFF", help_text="Hex color code")
    logo_url = models.URLField(blank=True)

    # Current Season Record
    wins = models.PositiveSmallIntegerField(default=0, help_text="Overall season wins")
    losses = models.PositiveSmallIntegerField(default=0, help_text="Overall season losses")
    conference_wins = models.PositiveSmallIntegerField(default=0, help_text="Conference wins")
    conference_losses = models.PositiveSmallIntegerField(default=0, help_text="Conference losses")

    # Program Overview & Stadium
    stadium = models.CharField(max_length=100, blank=True, help_text="Home stadium, e.g. 'Ohio Stadium'")
    head_coach = models.CharField(max_length=100, blank=True, help_text="e.g. 'Ryan Day'")

    class Meta:
        verbose_name = "College"
        verbose_name_plural = "Colleges"
        ordering = ['rank', 'name']

    def __str__(self):
        if self.rank:
            return f"#{self.rank} {self.full_name}"
        return self.full_name

    @property
    def full_name(self):
        if self.mascot:
            return f"{self.name} {self.mascot}".strip()
        return self.name

    @property
    def display_abbreviation(self):
        """
        Returns abbreviation if defined; otherwise falls back to school name.
        """
        return self.abbreviation if self.abbreviation else self.name

    @property
    def record(self):
        """Returns overall record string, e.g. '7-1'."""
        return f"{self.wins}-{self.losses}"

    @property
    def conference_record(self):
        """Returns in-conference record string, e.g. '4-1'."""
        return f"{self.conference_wins}-{self.conference_losses}"

    @property
    def rank_display(self):
        """Formatted ranking string (e.g. '#1', '#4', or '—' if unranked)."""
        return f"#{self.rank}" if self.rank else "—"
