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

    class Meta:
        verbose_name = "NFL Team"
        verbose_name_plural = "NFL Teams"
        ordering = ['city', 'name']

    def __str__(self):
        return f"{self.full_name} ({self.abbreviation})"

    @property
    def full_name(self):
        if self.city and self.name:
            # If city already in name or identical, prevent duplication
            if self.name.startswith(self.city):
                return self.name
            return f"{self.city} {self.name}".strip()
        return self.name or self.abbreviation

    @property
    def display_abbreviation(self):
        """Returns standard abbreviation, or full name if no abbreviation exists."""
        return self.abbreviation or self.full_name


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
    primary_color = models.CharField(max_length=7, default="#000000", help_text="Hex color code")
    secondary_color = models.CharField(max_length=7, default="#FFFFFF", help_text="Hex color code")
    logo_url = models.URLField(blank=True)

    class Meta:
        verbose_name = "College"
        verbose_name_plural = "Colleges"
        ordering = ['name']

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        if self.mascot:
            return f"{self.name} {self.mascot}".strip()
        return self.name

    @property
    def display_abbreviation(self):
        """
        Returns abbreviation if defined; otherwise falls back to school name
        (for teams where full name and abbreviation are the same).
        """
        return self.abbreviation if self.abbreviation else self.name

