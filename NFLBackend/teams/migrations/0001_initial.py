from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='College',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text="School name, e.g. 'Colorado', 'USC', 'Ohio State'", max_length=100, unique=True)),
                ('abbreviation', models.CharField(blank=True, help_text="Short identifier if recognized (e.g. 'CU', 'USC'). If none, same as name.", max_length=20)),
                ('mascot', models.CharField(blank=True, help_text="e.g. 'Buffaloes', 'Trojans'", max_length=50)),
                ('conference', models.CharField(blank=True, help_text="e.g. 'Big 12', 'Big Ten', 'SEC'", max_length=50)),
                ('primary_color', models.CharField(default='#000000', help_text='Hex color code', max_length=7)),
                ('secondary_color', models.CharField(default='#FFFFFF', help_text='Hex color code', max_length=7)),
                ('logo_url', models.URLField(blank=True)),
            ],
            options={
                'verbose_name': 'College',
                'verbose_name_plural': 'Colleges',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='NFLTeam',
            fields=[
                ('abbreviation', models.CharField(help_text='Official NFL abbreviation (e.g. CHI, KC, BAL)', max_length=5, primary_key=True, serialize=False)),
                ('city', models.CharField(blank=True, help_text='e.g. Chicago, Kansas City', max_length=50)),
                ('name', models.CharField(help_text='Nickname / mascot, e.g. Bears, Chiefs', max_length=50)),
                ('conference', models.CharField(blank=True, help_text='AFC or NFC', max_length=10)),
                ('division', models.CharField(blank=True, help_text='e.g. NFC North, AFC West', max_length=20)),
                ('primary_color', models.CharField(default='#000000', help_text='Hex code, e.g. #0B162A', max_length=7)),
                ('secondary_color', models.CharField(default='#FFFFFF', help_text='Hex code, e.g. #C83803', max_length=7)),
                ('logo_url', models.URLField(blank=True)),
            ],
            options={
                'verbose_name': 'NFL Team',
                'verbose_name_plural': 'NFL Teams',
                'ordering': ['city', 'name'],
            },
        ),
    ]

