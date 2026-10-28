import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('players', '0001_initial'),
        ('teams', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='player',
            name='college',
            field=models.ForeignKey(
                blank=True,
                help_text='College program / alma mater',
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='players',
                to='teams.college'
            ),
        ),
        migrations.AlterField(
            model_name='player',
            name='nfl_team',
            field=models.ForeignKey(
                blank=True,
                help_text='Associated NFL franchise',
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='players',
                to='teams.nflteam'
            ),
        ),
    ]

