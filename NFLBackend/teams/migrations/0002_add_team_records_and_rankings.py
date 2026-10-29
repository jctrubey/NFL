from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('teams', '0001_initial'),
    ]

    operations = [
        # NFLTeam fields
        migrations.AlterModelOptions(
            name='nflteam',
            options={'ordering': ['conference', 'division', 'name'], 'verbose_name': 'NFL Team', 'verbose_name_plural': 'NFL Teams'},
        ),
        migrations.AddField(
            model_name='nflteam',
            name='wins',
            field=models.PositiveSmallIntegerField(default=0, help_text='Current season wins'),
        ),
        migrations.AddField(
            model_name='nflteam',
            name='losses',
            field=models.PositiveSmallIntegerField(default=0, help_text='Current season losses'),
        ),
        migrations.AddField(
            model_name='nflteam',
            name='ties',
            field=models.PositiveSmallIntegerField(default=0, help_text='Current season ties'),
        ),

        # College fields
        migrations.AlterModelOptions(
            name='college',
            options={'ordering': ['rank', 'name'], 'verbose_name': 'College', 'verbose_name_plural': 'Colleges'},
        ),
        migrations.AddField(
            model_name='college',
            name='division',
            field=models.CharField(blank=True, default='FBS', help_text="Subdivision / Division, e.g. 'FBS'", max_length=50),
        ),
        migrations.AddField(
            model_name='college',
            name='rank',
            field=models.PositiveSmallIntegerField(blank=True, db_index=True, help_text='AP/CFP Top 25 ranking, if ranked (e.g. 1 for #1)', null=True),
        ),
        migrations.AddField(
            model_name='college',
            name='wins',
            field=models.PositiveSmallIntegerField(default=0, help_text='Overall season wins'),
        ),
        migrations.AddField(
            model_name='college',
            name='losses',
            field=models.PositiveSmallIntegerField(default=0, help_text='Overall season losses'),
        ),
        migrations.AddField(
            model_name='college',
            name='conference_wins',
            field=models.PositiveSmallIntegerField(default=0, help_text='Conference wins'),
        ),
        migrations.AddField(
            model_name='college',
            name='conference_losses',
            field=models.PositiveSmallIntegerField(default=0, help_text='Conference losses'),
        ),
    ]

