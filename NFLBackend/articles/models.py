from django.db import models


class Article(models.Model):
    """
    Represents an editorial piece, film study, statistical visualization,
    or scouting breakdown. Can be optionally linked to an NFL team,
    a college program, and/or an individual player.
    """
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, blank=True)
    category = models.CharField(
        max_length=60,
        default='Analysis',
        help_text="Tag/category (e.g. 'Chiefs Film Room', 'Cap Simulation Model', 'Interactive D3 Chart')"
    )
    badge_color = models.CharField(
        max_length=30,
        default='blue',
        help_text="Visual badge styling (e.g. 'red', 'emerald', 'purple', 'blue')"
    )
    published_date = models.DateField(
        help_text="Publication date (e.g. 2026-10-29)"
    )
    read_time = models.CharField(
        max_length=25,
        default='5 min read',
        help_text="Estimated read time (e.g. '6 min read')"
    )
    summary = models.TextField(
        help_text="Brief excerpt or deck summary displayed on card"
    )
    content = models.TextField(
        blank=True,
        help_text="Full article text or markdown content"
    )
    graphic_type = models.CharField(
        max_length=150,
        blank=True,
        help_text="Visualization / graphic preview description"
    )
    call_to_action = models.CharField(
        max_length=60,
        default='Read Analysis →',
        help_text="Button / link label (e.g. 'Read Chiefs Film Study →')"
    )

    # Optional relational links:
    nfl_team = models.ForeignKey(
        'teams.NFLTeam',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
        help_text="Linked NFL franchise (e.g. 'KC' for Kansas City Chiefs)"
    )
    college = models.ForeignKey(
        'teams.College',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
        help_text="Linked collegiate program"
    )
    player = models.ForeignKey(
        'players.Player',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
        help_text="Linked player or draft prospect"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date', '-id']
        indexes = [
            models.Index(fields=['published_date']),
            models.Index(fields=['nfl_team']),
            models.Index(fields=['player']),
            models.Index(fields=['college']),
        ]

    def __str__(self):
        return self.title

