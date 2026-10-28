import datetime
from django.core.management.base import BaseCommand
from teams.models import NFLTeam, College
from players.models import (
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

NFL_TEAMS_DATA = [
    # AFC East
    ('BUF', 'Buffalo', 'Bills', 'AFC', 'AFC East', '#00338D', '#C60C30'),
    ('MIA', 'Miami', 'Dolphins', 'AFC', 'AFC East', '#008E97', '#FC4C02'),
    ('NE', 'New England', 'Patriots', 'AFC', 'AFC East', '#002244', '#C60C30'),
    ('NYJ', 'New York', 'Jets', 'AFC', 'AFC East', '#125740', '#000000'),
    # AFC North
    ('BAL', 'Baltimore', 'Ravens', 'AFC', 'AFC North', '#241773', '#000000'),
    ('CIN', 'Cincinnati', 'Bengals', 'AFC', 'AFC North', '#FB4F14', '#000000'),
    ('CLE', 'Cleveland', 'Browns', 'AFC', 'AFC North', '#311D00', '#FF3C00'),
    ('PIT', 'Pittsburgh', 'Steelers', 'AFC', 'AFC North', '#FFB612', '#101820'),
    # AFC South
    ('HOU', 'Houston', 'Texans', 'AFC', 'AFC South', '#03202F', '#A71930'),
    ('IND', 'Indianapolis', 'Colts', 'AFC', 'AFC South', '#002C5F', '#A2AAAD'),
    ('JAX', 'Jacksonville', 'Jaguars', 'AFC', 'AFC South', '#006778', '#D7A22A'),
    ('TEN', 'Tennessee', 'Titans', 'AFC', 'AFC South', '#0C2340', '#4B92DB'),
    # AFC West
    ('DEN', 'Denver', 'Broncos', 'AFC', 'AFC West', '#FB4F14', '#002244'),
    ('KC', 'Kansas City', 'Chiefs', 'AFC', 'AFC West', '#E31837', '#FFB81C'),
    ('LV', 'Las Vegas', 'Raiders', 'AFC', 'AFC West', '#000000', '#A5ACAF'),
    ('LAC', 'Los Angeles', 'Chargers', 'AFC', 'AFC West', '#0080C6', '#FFC20E'),
    # NFC East
    ('DAL', 'Dallas', 'Cowboys', 'NFC', 'NFC East', '#003594', '#041E42'),
    ('NYG', 'New York', 'Giants', 'NFC', 'NFC East', '#0B2265', '#A71930'),
    ('PHI', 'Philadelphia', 'Eagles', 'NFC', 'NFC East', '#004C54', '#A5ACAF'),
    ('WAS', 'Washington', 'Commanders', 'NFC', 'NFC East', '#5A1414', '#FFB612'),
    # NFC North
    ('CHI', 'Chicago', 'Bears', 'NFC', 'NFC North', '#0B162A', '#C83803'),
    ('DET', 'Detroit', 'Lions', 'NFC', 'NFC North', '#0076B6', '#B0B7BC'),
    ('GB', 'Green Bay', 'Packers', 'NFC', 'NFC North', '#203731', '#FFB612'),
    ('MIN', 'Minnesota', 'Vikings', 'NFC', 'NFC North', '#4F2683', '#FFC62F'),
    # NFC South
    ('ATL', 'Atlanta', 'Falcons', 'NFC', 'NFC South', '#A71930', '#000000'),
    ('CAR', 'Carolina', 'Panthers', 'NFC', 'NFC South', '#0085CA', '#101820'),
    ('NO', 'New Orleans', 'Saints', 'NFC', 'NFC South', '#D3BC8D', '#101820'),
    ('TB', 'Tampa Bay', 'Buccaneers', 'NFC', 'NFC South', '#D50A0A', '#0A0A08'),
    # NFC West
    ('ARI', 'Arizona', 'Cardinals', 'NFC', 'NFC West', '#97233F', '#000000'),
    ('LAR', 'Los Angeles', 'Rams', 'NFC', 'NFC West', '#003594', '#FFA300'),
    ('SF', 'San Francisco', '49ers', 'NFC', 'NFC West', '#AA0000', '#B3995D'),
    ('SEA', 'Seattle', 'Seahawks', 'NFC', 'NFC West', '#002244', '#69BE28'),
]

COLLEGES_DATA = [
    ('Colorado', 'CU', 'Buffaloes', 'Big 12', '#CFB87C', '#000000'),
    ('USC', 'USC', 'Trojans', 'Big Ten', '#990000', '#FFC72C'),
    ('Boise State', 'BSU', 'Broncos', 'Mountain West', '#0033A0', '#D64309'),
    ('Penn State', 'PSU', 'Nittany Lions', 'Big Ten', '#041E42', '#FFFFFF'),
    ('LSU', 'LSU', 'Tigers', 'SEC', '#461D7C', '#FDD023'),
    ('Ohio State', 'OSU', 'Buckeyes', 'Big Ten', '#BB0000', '#666666'),
    ('Alabama', 'BAMA', 'Crimson Tide', 'SEC', '#9E1B32', '#FFFFFF'),
    ('Georgia', 'UGA', 'Bulldogs', 'SEC', '#BA0C2F', '#000000'),
    ('Texas', 'TEX', 'Longhorns', 'SEC', '#BF5700', '#FFFFFF'),
    ('Nebraska', 'NEB', 'Cornhuskers', 'Big Ten', '#E41C38', '#FDF2D9'),
    ('Louisville', 'LOU', 'Cardinals', 'ACC', '#AD0000', '#000000'),
    ('Texas Tech', 'TTU', 'Red Raiders', 'Big 12', '#CC0000', '#000000'),
    ('Michigan', 'MICH', 'Wolverines', 'Big Ten', '#00274C', '#FFCB05'),
    ('Notre Dame', 'ND', 'Fighting Irish', 'Independent', '#0C2340', '#C99700'),
    ('Oregon', 'ORE', 'Ducks', 'Big Ten', '#154733', '#FEE123'),
]


class Command(BaseCommand):
    help = 'Seeds database with 12 realistic players (2027 draft class & active NFL veterans)'

    def handle(self, *args, **options):
        self.stdout.write("Seeding NFL teams...")
        teams_map = {}
        for abbr, city, name, conf, div, p_col, s_col in NFL_TEAMS_DATA:
            team, _ = NFLTeam.objects.update_or_create(
                abbreviation=abbr,
                defaults={
                    'city': city,
                    'name': name,
                    'conference': conf,
                    'division': div,
                    'primary_color': p_col,
                    'secondary_color': s_col,
                }
            )
            teams_map[abbr] = team

        self.stdout.write("Seeding Colleges...")
        colleges_map = {}
        for name, abbr, mascot, conf, p_col, s_col in COLLEGES_DATA:
            college, _ = College.objects.update_or_create(
                name=name,
                defaults={
                    'abbreviation': abbr,
                    'mascot': mascot,
                    'conference': conf,
                    'primary_color': p_col,
                    'secondary_color': s_col,
                }
            )
            colleges_map[name] = college

        self.stdout.write("Seeding 12 sample players across 2027 draft class and active NFL pros...")
        # Clear existing player records to prevent duplicates
        Player.objects.all().delete()

        # =========================================================================
        # 2027 DRAFT PROSPECTS (Upcoming Draft)
        # =========================================================================

        # 1. Jeremiah Smith (2027 Prospect - WR, Ohio State)
        p1 = Player.objects.create(
            first_name='Jeremiah',
            last_name='Smith',
            position=Position.WR,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college=colleges_map.get('Ohio State'),
            nfl_team=None,
            jersey_number=4,
            birth_date=datetime.date(2005, 11, 29),
            draft_year=2027,
            consensus_draft_projection='Round 1 (Pick 1-3)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p1,
            height_inches=75.0,
            weight_lbs=215,
            arm_length_inches=33.0,
            hand_size_inches=10.0,
            wingspan_inches=79.5
        )
        CombineMetric.objects.create(
            player=p1,
            forty_yard_dash=4.39,
            ten_yard_split=1.49,
            twenty_yard_shuttle=4.05,
            three_cone_drill=6.82,
            vertical_jump_inches=39.5,
            broad_jump_inches=128,
            bench_press_reps=18,
            ras_score=9.85
        )
        ReceivingStat.objects.create(
            player=p1,
            season=2025,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Ohio State',
            games_played=12,
            games_started=12,
            targets=94,
            receptions=68,
            receiving_yards=1080,
            receiving_tds=12,
            yards_after_catch=420,
            drops=2,
            longest_reception=75
        )
        ReceivingStat.objects.create(
            player=p1,
            season=2026,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Ohio State',
            games_played=12,
            games_started=12,
            targets=110,
            receptions=82,
            receiving_yards=1340,
            receiving_tds=16,
            yards_after_catch=525,
            drops=1,
            longest_reception=80
        )

        # 2. Ryan Williams (2027 Prospect - WR, Alabama)
        p2 = Player.objects.create(
            first_name='Ryan',
            last_name='Williams',
            position=Position.WR,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college=colleges_map.get('Alabama'),
            nfl_team=None,
            jersey_number=2,
            birth_date=datetime.date(2007, 6, 1),
            draft_year=2027,
            consensus_draft_projection='Round 1 (Top 5)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p2,
            height_inches=72.0,
            weight_lbs=180,
            arm_length_inches=31.5,
            hand_size_inches=9.25,
            wingspan_inches=75.0
        )
        CombineMetric.objects.create(
            player=p2,
            forty_yard_dash=4.36,
            ten_yard_split=1.48,
            twenty_yard_shuttle=4.02,
            three_cone_drill=6.78,
            vertical_jump_inches=40.5,
            broad_jump_inches=130,
            bench_press_reps=14,
            ras_score=9.72
        )
        ReceivingStat.objects.create(
            player=p2,
            season=2025,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Alabama',
            games_played=12,
            games_started=12,
            targets=78,
            receptions=54,
            receiving_yards=920,
            receiving_tds=10,
            yards_after_catch=390,
            drops=3,
            longest_reception=75
        )
        ReceivingStat.objects.create(
            player=p2,
            season=2026,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Alabama',
            games_played=12,
            games_started=12,
            targets=98,
            receptions=74,
            receiving_yards=1210,
            receiving_tds=14,
            yards_after_catch=480,
            drops=2,
            longest_reception=84
        )

        # 3. Dylan Raiola (2027 Prospect - QB, Nebraska)
        p3 = Player.objects.create(
            first_name='Dylan',
            last_name='Raiola',
            position=Position.QB,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college=colleges_map.get('Nebraska'),
            nfl_team=None,
            jersey_number=15,
            birth_date=2005 and datetime.date(2005, 5, 9),
            draft_year=2027,
            consensus_draft_projection='Round 1 (Top 10)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p3,
            height_inches=75.0,
            weight_lbs=220,
            arm_length_inches=32.5,
            hand_size_inches=9.75,
            wingspan_inches=77.5
        )
        CombineMetric.objects.create(
            player=p3,
            forty_yard_dash=4.75,
            ten_yard_split=1.65,
            twenty_yard_shuttle=4.30,
            three_cone_drill=7.15,
            vertical_jump_inches=33.0,
            broad_jump_inches=115,
            bench_press_reps=19,
            ras_score=8.20
        )
        PassingStat.objects.create(
            player=p3,
            season=2025,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Nebraska',
            games_played=12,
            games_started=12,
            completions=265,
            attempts=395,
            passing_yards=3180,
            passing_tds=24,
            interceptions=9,
            sacks_taken=22,
            sack_yards_lost=140,
            passer_rating=152.4
        )
        PassingStat.objects.create(
            player=p3,
            season=2026,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Nebraska',
            games_played=12,
            games_started=12,
            completions=315,
            attempts=450,
            passing_yards=3890,
            passing_tds=34,
            interceptions=7,
            sacks_taken=18,
            sack_yards_lost=115,
            passer_rating=166.8
        )

        # 4. Colin Simmons (2027 Prospect - EDGE, Texas)
        p4 = Player.objects.create(
            first_name='Colin',
            last_name='Simmons',
            position=Position.EDGE,
            player_type=PlayerType.COLLEGE_PROSPECT,
            college=colleges_map.get('Texas'),
            nfl_team=None,
            jersey_number=11,
            birth_date=datetime.date(2005, 12, 10),
            draft_year=2027,
            consensus_draft_projection='Round 1 (Top 10)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p4,
            height_inches=75.0,
            weight_lbs=245,
            arm_length_inches=33.5,
            hand_size_inches=9.5,
            wingspan_inches=79.0
        )
        CombineMetric.objects.create(
            player=p4,
            forty_yard_dash=4.52,
            ten_yard_split=1.55,
            twenty_yard_shuttle=4.18,
            three_cone_drill=6.95,
            vertical_jump_inches=36.5,
            broad_jump_inches=124,
            bench_press_reps=23,
            ras_score=9.55
        )
        DefensiveStat.objects.create(
            player=p4,
            season=2025,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Texas',
            games_played=12,
            games_started=12,
            solo_tackles=26,
            assisted_tackles=10,
            total_tackles=36,
            tackles_for_loss=11.5,
            sacks=8.5,
            quarterback_hits=16,
            interceptions=0,
            interception_yards=0,
            interception_tds=0,
            pass_breakups=2,
            forced_fumbles=2,
            fumble_recoveries=1
        )
        DefensiveStat.objects.create(
            player=p4,
            season=2026,
            level=CompetitionLevel.COLLEGE,
            team_or_school='Texas',
            games_played=12,
            games_started=12,
            solo_tackles=34,
            assisted_tackles=14,
            total_tackles=48,
            tackles_for_loss=17.0,
            sacks=13.5,
            quarterback_hits=24,
            interceptions=1,
            interception_yards=12,
            interception_tds=0,
            pass_breakups=4,
            forced_fumbles=3,
            fumble_recoveries=1
        )

        # =========================================================================
        # ACTIVE NFL PROS (Drafted in 2025 or earlier)
        # =========================================================================

        # 5. Travis Hunter (Drafted 2025 - Active NFL Player, NE Patriots)
        p5 = Player.objects.create(
            first_name='Travis',
            last_name='Hunter',
            position=Position.CB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Colorado'),
            nfl_team=teams_map.get('NE'),
            jersey_number=12,
            birth_date=datetime.date(2003, 5, 18),
            draft_year=2025,
            draft_round=1,
            draft_pick=2,
            consensus_draft_projection='Round 1 (Pick 2)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p5,
            height_inches=73.0,
            weight_lbs=185,
            arm_length_inches=31.75,
            hand_size_inches=9.25,
            wingspan_inches=76.5
        )
        CombineMetric.objects.create(
            player=p5,
            forty_yard_dash=4.38,
            ten_yard_split=1.51,
            twenty_yard_shuttle=4.08,
            three_cone_drill=6.85,
            vertical_jump_inches=38.5,
            broad_jump_inches=126,
            bench_press_reps=14,
            ras_score=9.62
        )
        DefensiveStat.objects.create(
            player=p5,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Patriots',
            games_played=16,
            games_started=16,
            solo_tackles=38,
            assisted_tackles=9,
            total_tackles=47,
            tackles_for_loss=2.0,
            sacks=0.5,
            quarterback_hits=1,
            interceptions=3,
            interception_yards=42,
            interception_tds=1,
            pass_breakups=12,
            forced_fumbles=1,
            fumble_recoveries=0
        )
        ReceivingStat.objects.create(
            player=p5,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Patriots',
            games_played=16,
            games_started=4,
            targets=35,
            receptions=26,
            receiving_yards=345,
            receiving_tds=3,
            yards_after_catch=160,
            drops=1,
            longest_reception=48
        )

        # 6. Shedeur Sanders (Drafted 2025 - Active NFL Player, LV Raiders)
        p6 = Player.objects.create(
            first_name='Shedeur',
            last_name='Sanders',
            position=Position.QB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Colorado'),
            nfl_team=teams_map.get('LV'),
            jersey_number=2,
            birth_date=datetime.date(2002, 2, 7),
            draft_year=2025,
            draft_round=1,
            draft_pick=4,
            consensus_draft_projection='Round 1 (Pick 4)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p6,
            height_inches=74.0,
            weight_lbs=215,
            arm_length_inches=32.25,
            hand_size_inches=9.5,
            wingspan_inches=77.0
        )
        CombineMetric.objects.create(
            player=p6,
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
            player=p6,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Raiders',
            games_played=15,
            games_started=15,
            completions=295,
            attempts=460,
            passing_yards=3240,
            passing_tds=20,
            interceptions=11,
            sacks_taken=42,
            sack_yards_lost=285,
            passer_rating=88.6
        )
        RushingStat.objects.create(
            player=p6,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Raiders',
            games_played=15,
            games_started=15,
            rushing_attempts=55,
            rushing_yards=185,
            rushing_tds=3,
            yards_after_contact=92,
            broken_tackles=5,
            fumbles_lost=3,
            longest_rush=22
        )

        # 7. Ashton Jeanty (Drafted 2025 - Active NFL Player, Dallas Cowboys)
        p7 = Player.objects.create(
            first_name='Ashton',
            last_name='Jeanty',
            position=Position.RB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Boise State'),
            nfl_team=teams_map.get('DAL'),
            jersey_number=2,
            birth_date=datetime.date(2003, 12, 2),
            draft_year=2025,
            draft_round=1,
            draft_pick=8,
            consensus_draft_projection='Round 1 (Pick 8)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p7,
            height_inches=69.0,
            weight_lbs=215,
            arm_length_inches=30.5,
            hand_size_inches=9.25,
            wingspan_inches=73.5
        )
        CombineMetric.objects.create(
            player=p7,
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
            player=p7,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Cowboys',
            games_played=17,
            games_started=17,
            rushing_attempts=240,
            rushing_yards=1180,
            rushing_tds=11,
            yards_after_contact=790,
            broken_tackles=42,
            fumbles_lost=1,
            longest_rush=64
        )
        ReceivingStat.objects.create(
            player=p7,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Cowboys',
            games_played=17,
            games_started=17,
            targets=42,
            receptions=34,
            receiving_yards=285,
            receiving_tds=2,
            yards_after_catch=270,
            drops=1,
            longest_reception=36
        )

        # 8. Caleb Williams (Drafted 2024 - Active NFL Player, Chicago Bears)
        p8 = Player.objects.create(
            first_name='Caleb',
            last_name='Williams',
            position=Position.QB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('USC'),
            nfl_team=teams_map.get('CHI'),
            jersey_number=18,
            birth_date=datetime.date(2001, 11, 18),
            draft_year=2024,
            draft_round=1,
            draft_pick=1,
            consensus_draft_projection='Round 1 (Pick 1)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p8,
            height_inches=73.1,
            weight_lbs=215,
            arm_length_inches=32.0,
            hand_size_inches=9.75,
            wingspan_inches=76.0
        )
        CombineMetric.objects.create(
            player=p8,
            forty_yard_dash=4.59,
            ten_yard_split=1.56,
            twenty_yard_shuttle=4.15,
            three_cone_drill=7.00,
            vertical_jump_inches=36.0,
            broad_jump_inches=120,
            bench_press_reps=20,
            ras_score=8.95
        )
        PassingStat.objects.create(
            player=p8,
            season=2024,
            level=CompetitionLevel.NFL,
            team_or_school='Bears',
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
        PassingStat.objects.create(
            player=p8,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Bears',
            games_played=17,
            games_started=17,
            completions=345,
            attempts=515,
            passing_yards=4050,
            passing_tds=29,
            interceptions=9,
            sacks_taken=38,
            sack_yards_lost=240,
            passer_rating=99.2
        )
        RushingStat.objects.create(
            player=p8,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Bears',
            games_played=17,
            games_started=17,
            rushing_attempts=72,
            rushing_yards=430,
            rushing_tds=4,
            yards_after_contact=180,
            broken_tackles=12,
            fumbles_lost=2,
            longest_rush=35
        )

        # 9. Justin Jefferson (Drafted 2020 - Active NFL Player, Minnesota Vikings)
        p9 = Player.objects.create(
            first_name='Justin',
            last_name='Jefferson',
            position=Position.WR,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('LSU'),
            nfl_team=teams_map.get('MIN'),
            jersey_number=18,
            birth_date=datetime.date(1999, 6, 16),
            draft_year=2020,
            draft_round=1,
            draft_pick=22,
            consensus_draft_projection='Round 1 (Pick 22)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p9,
            height_inches=73.25,
            weight_lbs=195,
            arm_length_inches=30.75,
            hand_size_inches=9.12,
            wingspan_inches=75.25
        )
        CombineMetric.objects.create(
            player=p9,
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
            player=p9,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Vikings',
            games_played=17,
            games_started=17,
            targets=156,
            receptions=108,
            receiving_yards=1610,
            receiving_tds=11,
            yards_after_catch=510,
            drops=2,
            longest_reception=82
        )

        # 10. Micah Parsons (Drafted 2021 - Active NFL Player, Dallas Cowboys)
        p10 = Player.objects.create(
            first_name='Micah',
            last_name='Parsons',
            position=Position.EDGE,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Penn State'),
            nfl_team=teams_map.get('DAL'),
            jersey_number=11,
            birth_date=datetime.date(1999, 5, 26),
            draft_year=2021,
            draft_round=1,
            draft_pick=12,
            consensus_draft_projection='Round 1 (Pick 12)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p10,
            height_inches=75.0,
            weight_lbs=245,
            arm_length_inches=31.5,
            hand_size_inches=10.25,
            wingspan_inches=78.0
        )
        CombineMetric.objects.create(
            player=p10,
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
            player=p10,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Cowboys',
            games_played=16,
            games_started=16,
            solo_tackles=39,
            assisted_tackles=15,
            total_tackles=54,
            tackles_for_loss=15.0,
            sacks=14.5,
            quarterback_hits=31,
            interceptions=0,
            interception_yards=0,
            interception_tds=0,
            pass_breakups=3,
            forced_fumbles=3,
            fumble_recoveries=1
        )

        # 11. Lamar Jackson (Drafted 2018 - Active NFL Player, Baltimore Ravens)
        p11 = Player.objects.create(
            first_name='Lamar',
            last_name='Jackson',
            position=Position.QB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Louisville'),
            nfl_team=teams_map.get('BAL'),
            jersey_number=8,
            birth_date=datetime.date(1997, 1, 7),
            draft_year=2018,
            draft_round=1,
            draft_pick=32,
            consensus_draft_projection='Round 1 (Pick 32)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p11,
            height_inches=74.0,
            weight_lbs=215,
            arm_length_inches=33.25,
            hand_size_inches=9.5,
            wingspan_inches=77.0
        )
        CombineMetric.objects.create(
            player=p11,
            forty_yard_dash=4.34,
            ten_yard_split=1.45,
            twenty_yard_shuttle=4.05,
            three_cone_drill=6.75,
            vertical_jump_inches=38.0,
            broad_jump_inches=126,
            bench_press_reps=18,
            ras_score=9.90
        )
        PassingStat.objects.create(
            player=p11,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Ravens',
            games_played=16,
            games_started=16,
            completions=305,
            attempts=440,
            passing_yards=3780,
            passing_tds=31,
            interceptions=6,
            sacks_taken=32,
            sack_yards_lost=185,
            passer_rating=109.4
        )
        RushingStat.objects.create(
            player=p11,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Ravens',
            games_played=16,
            games_started=16,
            rushing_attempts=142,
            rushing_yards=895,
            rushing_tds=7,
            yards_after_contact=440,
            broken_tackles=32,
            fumbles_lost=2,
            longest_rush=52
        )

        # 12. Patrick Mahomes (Drafted 2017 - Active NFL Player, Kansas City Chiefs)
        p12 = Player.objects.create(
            first_name='Patrick',
            last_name='Mahomes',
            position=Position.QB,
            player_type=PlayerType.NFL_PLAYER,
            college=colleges_map.get('Texas Tech'),
            nfl_team=teams_map.get('KC'),
            jersey_number=15,
            birth_date=datetime.date(1995, 9, 17),
            draft_year=2017,
            draft_round=1,
            draft_pick=10,
            consensus_draft_projection='Round 1 (Pick 10)',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p12,
            height_inches=74.5,
            weight_lbs=225,
            arm_length_inches=33.25,
            hand_size_inches=9.25,
            wingspan_inches=78.0
        )
        CombineMetric.objects.create(
            player=p12,
            forty_yard_dash=4.80,
            ten_yard_split=1.65,
            twenty_yard_shuttle=4.08,
            three_cone_drill=6.88,
            vertical_jump_inches=30.0,
            broad_jump_inches=114,
            bench_press_reps=17,
            ras_score=7.85
        )
        PassingStat.objects.create(
            player=p12,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Chiefs',
            games_played=17,
            games_started=17,
            completions=415,
            attempts=615,
            passing_yards=4680,
            passing_tds=37,
            interceptions=11,
            sacks_taken=28,
            sack_yards_lost=195,
            passer_rating=102.8
        )
        RushingStat.objects.create(
            player=p12,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Chiefs',
            games_played=17,
            games_started=17,
            rushing_attempts=62,
            rushing_yards=280,
            rushing_tds=3,
            yards_after_contact=110,
            broken_tackles=6,
            fumbles_lost=1,
            longest_rush=28
        )

        # ---------------------------------------------------------
        # Player 13: Nick Chubb (NFL Free Agent, RB, Georgia)
        # ---------------------------------------------------------
        p13 = Player.objects.create(
            first_name='Nick',
            last_name='Chubb',
            position=Position.RB,
            player_type=PlayerType.FREE_AGENT,
            college=colleges_map['UGA'],
            nfl_team=None,
            jersey_number=24,
            birth_date=datetime.date(1995, 12, 27),
            draft_year=2018,
            draft_round=2,
            draft_pick=35,
            consensus_draft_projection='',
            headshot_url=''
        )
        PhysicalMeasurement.objects.create(
            player=p13,
            height_inches=71,
            weight_lbs=227,
            arm_length_inches=32.0,
            hand_size_inches=9.6,
            wingspan_inches=76.5
        )
        CombineMetric.objects.create(
            player=p13,
            forty_yard_dash=4.52,
            ten_yard_split=1.62,
            twenty_yard_shuttle=4.25,
            three_cone_drill=7.09,
            vertical_jump_inches=38.5,
            broad_jump_inches=128,
            bench_press_reps=29,
            ras_score=8.85
        )
        RushingStat.objects.create(
            player=p13,
            season=2025,
            level=CompetitionLevel.NFL,
            team_or_school='Browns',
            games_played=12,
            games_started=10,
            rushing_attempts=172,
            rushing_yards=815,
            rushing_tds=5,
            yards_after_contact=510,
            broken_tackles=22,
            fumbles_lost=1,
            longest_rush=44
        )

        self.stdout.write(self.style.SUCCESS("Successfully seeded 13 NFL players, free agents & 2027 prospects with stats!"))
