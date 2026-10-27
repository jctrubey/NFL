import datetime
from django.core.management.base import BaseCommand
from prospects.models import (
    Player,
    Position,
    PlayerType,
    CompetitionLevel,
    PhysicalMeasurement,
    CombineMetric,
    PassingStat,
    RushingStat,
    ReceivingStat,
    DefensiveStat,
)


class Command(BaseCommand):
    help = 'Seeds database with realistic NFL players and college draft prospects'

    def handle(self, *args, **options):
        self.stdout.write("Seeding sample player and stats data...")
        # Clear existing sample data
        Player.objects.all().delete()

        # 1. Travis Hunter (Two-way College Prospect - CB/WR)
        th = Player.objects.create(
            first_name='Travis',
            last_name='Hunter',
            position=Position.CB,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college='Colorado',
            nfl_team='',
            jersey_number=12,
            birth_date=datetime.date(2003, 5, 18),
            draft_year=2025,
            consensus_draft_projection='Round 1 (Top 3)',
            headshot_url='https://images.unsplash.com/photo-1566577739112-5180d4bf9390?w=300'
        )
        PhysicalMeasurement.objects.create(
            player=th,
            height_inches=73.0,
            weight_lbs=185,
            arm_length_inches=31.75,
            hand_size_inches=9.25,
            wingspan_inches=76.5
        )
        CombineMetric.objects.create(
            player=th,
            forty_yard_dash=4.38,
            ten_yard_split=1.51,
            twenty_yard_shuttle=4.08,
            three_cone_drill=6.85,
            vertical_jump_inches=38.5,
            broad_jump_inches=126,
            bench_press_reps=14,
            ras_score=9.62
        )
        ReceivingStat.objects.create(
            player=th,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Colorado',
            games_played=12,
            games_started=12,
            targets=115,
            receptions=92,
            receiving_yards=1152,
            receiving_tds=14,
            yards_after_catch=410,
            drops=2,
            longest_reception=68
        )
        DefensiveStat.objects.create(
            player=th,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Colorado',
            games_played=12,
            games_started=12,
            solo_tackles=24,
            assisted_tackles=7,
            total_tackles=31,
            tackles_for_loss=1.0,
            sacks=0.0,
            quarterback_hits=0,
            interceptions=4,
            interception_yards=54,
            interception_tds=0,
            pass_breakups=8,
            forced_fumbles=1,
            fumble_recoveries=0
        )

        # 2. Shedeur Sanders (College Prospect - QB)
        ss = Player.objects.create(
            first_name='Shedeur',
            last_name='Sanders',
            position=Position.QB,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college='Colorado',
            nfl_team='',
            jersey_number=2,
            birth_date=datetime.date(2002, 2, 7),
            draft_year=2025,
            consensus_draft_projection='Round 1 (Pick 1-10)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=ss,
            height_inches=74.0,
            weight_lbs=215,
            arm_length_inches=32.25,
            hand_size_inches=9.5,
            wingspan_inches=77.0
        )
        CombineMetric.objects.create(
            player=ss,
            forty_yard_dash=4.65,
            ten_yard_split=1.60,
            twenty_yard_shuttle=4.25,
            three_cone_drill=7.10,
            vertical_jump_inches=34.0,
            broad_jump_inches=118,
            bench_press_reps=18,
            ras_score=8.15
        )
        PassingStat.objects.create(
            player=ss,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Colorado',
            games_played=12,
            games_started=12,
            completions=330,
            attempts=445,
            passing_yards=3926,
            passing_tds=35,
            interceptions=8,
            sacks_taken=34,
            sack_yards_lost=210,
            passer_rating=168.2
        )
        RushingStat.objects.create(
            player=ss,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Colorado',
            games_played=12,
            games_started=12,
            rushing_attempts=85,
            rushing_yards=145,
            rushing_tds=4,
            yards_after_contact=82,
            broken_tackles=6,
            fumbles_lost=2,
            longest_rush=26
        )

        # 3. Ashton Jeanty (College Prospect - RB)
        aj = Player.objects.create(
            first_name='Ashton',
            last_name='Jeanty',
            position=Position.RB,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college='Boise State',
            nfl_team='',
            jersey_number=2,
            birth_date=datetime.date(2003, 12, 2),
            draft_year=2025,
            consensus_draft_projection='Round 1 (Top 15)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=aj,
            height_inches=69.0,
            weight_lbs=215,
            arm_length_inches=30.5,
            hand_size_inches=9.25,
            wingspan_inches=73.5
        )
        CombineMetric.objects.create(
            player=aj,
            forty_yard_dash=4.44,
            ten_yard_split=1.52,
            twenty_yard_shuttle=4.12,
            three_cone_drill=6.92,
            vertical_jump_inches=38.0,
            broad_jump_inches=125,
            bench_press_reps=25,
            ras_score=9.48
        )
        RushingStat.objects.create(
            player=aj,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Boise State',
            games_played=13,
            games_started=13,
            rushing_attempts=345,
            rushing_yards=2497,
            rushing_tds=29,
            yards_after_contact=1840,
            broken_tackles=125,
            fumbles_lost=1,
            longest_rush=83
        )
        ReceivingStat.objects.create(
            player=aj,
            season=2024,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Boise State',
            games_played=13,
            games_started=13,
            targets=30,
            receptions=23,
            receiving_yards=195,
            receiving_tds=1,
            yards_after_catch=210,
            drops=1,
            longest_reception=27
        )

        # 4. Caleb Williams (Active NFL Player - QB)
        cw = Player.objects.create(
            first_name='Caleb',
            last_name='Williams',
            position=Position.QB,
            player_type=PlayerType.NFL_PLAYER,
            college='USC',
            nfl_team='CHI',
            jersey_number=18,
            birth_date=datetime.date(2001, 11, 18),
            draft_year=2024,
            draft_round=1,
            draft_pick=1,
            consensus_draft_projection='Round 1 (Pick 1)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=cw,
            height_inches=73.1,
            weight_lbs=215,
            arm_length_inches=32.0,
            hand_size_inches=9.75,
            wingspan_inches=76.0
        )
        CombineMetric.objects.create(
            player=cw,
            forty_yard_dash=4.59,
            ten_yard_split=1.56,
            twenty_yard_shuttle=4.15,
            three_cone_drill=7.00,
            vertical_jump_inches=36.0,
            broad_jump_inches=120,
            bench_press_reps=20,
            ras_score=8.95
        )
        # College Season (2023)
        PassingStat.objects.create(
            player=cw,
            season=2023,
            level=CompetitionLevel.COLLEGE,
            team_or_school='USC',
            games_played=12,
            games_started=12,
            completions=266,
            attempts=388,
            passing_yards=3633,
            passing_tds=30,
            interceptions=5,
            sacks_taken=33,
            sack_yards_lost=205,
            passer_rating=170.1
        )
        # NFL Rookie Season (2024)
        PassingStat.objects.create(
            player=cw,
            season=2024,
            level=CompetitionLevel.NFL,
            team_or_school='CHI',
            games_played=17,
            games_started=17,
            completions=355,
            attempts=560,
            passing_yards=3680,
            passing_tds=22,
            interceptions=7,
            sacks_taken=68,
            sack_yards_lost=445,
            passer_rating=87.5
        )
        RushingStat.objects.create(
            player=cw,
            season=2024,
            level=CompetitionLevel.NFL,
            team_or_school='CHI',
            games_played=17,
            games_started=17,
            rushing_attempts=82,
            rushing_yards=485,
            rushing_tds=3,
            yards_after_contact=165,
            broken_tackles=14,
            fumbles_lost=4,
            longest_rush=30
        )

        # 5. Justin Jefferson (Active NFL Player - WR)
        jj = Player.objects.create(
            first_name='Justin',
            last_name='Jefferson',
            position=Position.WR,
            player_type=PlayerType.NFL_PLAYER,
            college='LSU',
            nfl_team='MIN',
            jersey_number=18,
            birth_date=datetime.date(1999, 6, 16),
            draft_year=2020,
            draft_round=1,
            draft_pick=22,
            consensus_draft_projection='Round 1 (Pick 20-25)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=jj,
            height_inches=73.25,
            weight_lbs=195,
            arm_length_inches=30.75,
            hand_size_inches=9.12,
            wingspan_inches=75.25
        )
        CombineMetric.objects.create(
            player=jj,
            forty_yard_dash=4.43,
            ten_yard_split=1.57,
            twenty_yard_shuttle=4.19,
            three_cone_drill=6.89,
            vertical_jump_inches=37.5,
            broad_jump_inches=126,
            bench_press_reps=16,
            ras_score=9.69
        )
        ReceivingStat.objects.create(
            player=jj,
            season=2024,
            level=CompetitionLevel.NFL,
            team_or_school='MIN',
            games_played=17,
            games_started=17,
            targets=154,
            receptions=103,
            receiving_yards=1530,
            receiving_tds=10,
            yards_after_catch=485,
            drops=3,
            longest_reception=97
        )

        # 6. Micah Parsons (Active NFL Player - EDGE/LB)
        mp = Player.objects.create(
            first_name='Micah',
            last_name='Parsons',
            position=Position.EDGE,
            player_type=PlayerType.NFL_PLAYER,
            college='Penn State',
            nfl_team='DAL',
            jersey_number=11,
            birth_date=datetime.date(1999, 5, 26),
            draft_year=2021,
            draft_round=1,
            draft_pick=12,
            consensus_draft_projection='Round 1 (Top 15)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=mp,
            height_inches=75.0,
            weight_lbs=245,
            arm_length_inches=31.5,
            hand_size_inches=10.25,
            wingspan_inches=78.0
        )
        CombineMetric.objects.create(
            player=mp,
            forty_yard_dash=4.39,
            ten_yard_split=1.52,
            twenty_yard_shuttle=4.15,
            three_cone_drill=6.98,
            vertical_jump_inches=34.0,
            broad_jump_inches=126,
            bench_press_reps=24,
            ras_score=9.88
        )
        DefensiveStat.objects.create(
            player=mp,
            season=2024,
            level=CompetitionLevel.NFL,
            team_or_school='DAL',
            games_played=13,
            games_started=13,
            solo_tackles=32,
            assisted_tackles=14,
            total_tackles=46,
            tackles_for_loss=12.0,
            sacks=12.5,
            quarterback_hits=26,
            interceptions=0,
            interception_yards=0,
            interception_tds=0,
            pass_breakups=2,
            forced_fumbles=2,
            fumble_recoveries=1
        )

        self.stdout.write(self.style.SUCCESS("Successfully seeded sample NFL players and prospects!"))

