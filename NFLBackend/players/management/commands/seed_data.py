import datetime
from django.core.management.base import BaseCommand
from teams.models import NFLTeam, College
from games.models import NFLGame, CollegeGame, GameStatus, NFLSeasonType, CollegeSeasonType
from articles.models import Article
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
    ('BUF', 'Buffalo', 'Bills', 'AFC', 'AFC East', '#00338D', '#C60C30', 6, 2, 0),
    ('MIA', 'Miami', 'Dolphins', 'AFC', 'AFC East', '#008E97', '#FC4C02', 4, 4, 0),
    ('NYJ', 'New York', 'Jets', 'AFC', 'AFC East', '#125740', '#000000', 3, 5, 0),
    ('NE', 'New England', 'Patriots', 'AFC', 'AFC East', '#002244', '#C60C30', 2, 6, 0),
    # AFC North
    ('BAL', 'Baltimore', 'Ravens', 'AFC', 'AFC North', '#241773', '#000000', 6, 2, 0),
    ('PIT', 'Pittsburgh', 'Steelers', 'AFC', 'AFC North', '#FFB612', '#101820', 5, 3, 0),
    ('CIN', 'Cincinnati', 'Bengals', 'AFC', 'AFC North', '#FB4F14', '#000000', 4, 4, 0),
    ('CLE', 'Cleveland', 'Browns', 'AFC', 'AFC North', '#311D00', '#FF3C00', 2, 6, 0),
    # AFC South
    ('HOU', 'Houston', 'Texans', 'AFC', 'AFC South', '#03202F', '#A71930', 6, 2, 0),
    ('IND', 'Indianapolis', 'Colts', 'AFC', 'AFC South', '#002C5F', '#A2AAAD', 4, 4, 0),
    ('JAX', 'Jacksonville', 'Jaguars', 'AFC', 'AFC South', '#006778', '#D7A22A', 2, 6, 0),
    ('TEN', 'Tennessee', 'Titans', 'AFC', 'AFC South', '#0C2340', '#4B92DB', 1, 7, 0),
    # AFC West
    ('KC', 'Kansas City', 'Chiefs', 'AFC', 'AFC West', '#E31837', '#FFB81C', 7, 0, 0),
    ('DEN', 'Denver', 'Broncos', 'AFC', 'AFC West', '#FB4F14', '#002244', 5, 3, 0),
    ('LAC', 'Los Angeles', 'Chargers', 'AFC', 'AFC West', '#0080C6', '#FFC20E', 4, 3, 0),
    ('LV', 'Las Vegas', 'Raiders', 'AFC', 'AFC West', '#000000', '#A5ACAF', 2, 6, 0),
    # NFC East
    ('PHI', 'Philadelphia', 'Eagles', 'NFC', 'NFC East', '#004C54', '#A5ACAF', 6, 2, 0),
    ('WAS', 'Washington', 'Commanders', 'NFC', 'NFC East', '#5A1414', '#FFB612', 6, 2, 0),
    ('DAL', 'Dallas', 'Cowboys', 'NFC', 'NFC East', '#003594', '#041E42', 3, 4, 0),
    ('NYG', 'New York', 'Giants', 'NFC', 'NFC East', '#0B2265', '#A71930', 2, 6, 0),
    # NFC North
    ('DET', 'Detroit', 'Lions', 'NFC', 'NFC North', '#0076B6', '#B0B7BC', 6, 1, 0),
    ('GB', 'Green Bay', 'Packers', 'NFC', 'NFC North', '#203731', '#FFB612', 6, 2, 0),
    ('MIN', 'Minnesota', 'Vikings', 'NFC', 'NFC North', '#4F2683', '#FFC62F', 5, 2, 0),
    ('CHI', 'Chicago', 'Bears', 'NFC', 'NFC North', '#0B162A', '#C83803', 4, 3, 0),
    # NFC South
    ('ATL', 'Atlanta', 'Falcons', 'NFC', 'NFC South', '#A71930', '#000000', 5, 3, 0),
    ('TB', 'Tampa Bay', 'Buccaneers', 'NFC', 'NFC South', '#D50A0A', '#0A0A08', 4, 4, 0),
    ('NO', 'New Orleans', 'Saints', 'NFC', 'NFC South', '#D3BC8D', '#101820', 2, 6, 0),
    ('CAR', 'Carolina', 'Panthers', 'NFC', 'NFC South', '#0085CA', '#101820', 1, 7, 0),
    # NFC West
    ('ARI', 'Arizona', 'Cardinals', 'NFC', 'NFC West', '#97233F', '#000000', 4, 4, 0),
    ('SF', 'San Francisco', '49ers', 'NFC', 'NFC West', '#AA0000', '#B3995D', 4, 4, 0),
    ('SEA', 'Seattle', 'Seahawks', 'NFC', 'NFC West', '#002244', '#69BE28', 4, 4, 0),
    ('LAR', 'Los Angeles', 'Rams', 'NFC', 'NFC West', '#003594', '#FFA300', 3, 4, 0),
]

COLLEGES_DATA = [
    # (name, abbr, mascot, conf, p_col, s_col, rank, div, wins, losses, conf_wins, conf_losses)
    ('Texas', 'TEX', 'Longhorns', 'SEC', '#BF5700', '#FFFFFF', 1, 'FBS', 7, 1, 3, 1),
    ('Ohio State', 'OSU', 'Buckeyes', 'Big Ten', '#BB0000', '#666666', 2, 'FBS', 7, 1, 4, 1),
    ('Georgia', 'UGA', 'Bulldogs', 'SEC', '#BA0C2F', '#000000', 3, 'FBS', 7, 1, 5, 1),
    ('Penn State', 'PSU', 'Nittany Lions', 'Big Ten', '#041E42', '#FFFFFF', 4, 'FBS', 7, 1, 4, 1),
    ('Oregon', 'ORE', 'Ducks', 'Big Ten', '#154733', '#FEE123', 5, 'FBS', 8, 0, 5, 0),
    ('Tennessee', 'TENN', 'Volunteers', 'SEC', '#FF8200', '#FFFFFF', 6, 'FBS', 7, 1, 4, 1),
    ('Alabama', 'BAMA', 'Crimson Tide', 'SEC', '#9E1B32', '#FFFFFF', 7, 'FBS', 6, 2, 3, 2),
    ('Notre Dame', 'ND', 'Fighting Irish', 'Independent', '#0C2340', '#C99700', 8, 'FBS', 7, 1, 0, 0),
    ('Ole Miss', 'MISS', 'Rebels', 'SEC', '#CE1126', '#14234B', 9, 'FBS', 6, 2, 2, 2),
    ('LSU', 'LSU', 'Tigers', 'SEC', '#461D7C', '#FDD023', 10, 'FBS', 6, 2, 3, 1),
    ('Clemson', 'CLEM', 'Tigers', 'ACC', '#F56600', '#522D80', 11, 'FBS', 6, 2, 5, 1),
    ('Boise State', 'BSU', 'Broncos', 'Mountain West', '#0033A0', '#D64309', 12, 'FBS', 7, 1, 4, 0),
    ('Michigan', 'MICH', 'Wolverines', 'Big Ten', '#00274C', '#FFCB05', 14, 'FBS', 5, 3, 3, 2),
    ('Louisville', 'LOU', 'Cardinals', 'ACC', '#AD0000', '#000000', 18, 'FBS', 5, 3, 3, 2),
    ('Colorado', 'CU', 'Buffaloes', 'Big 12', '#CFB87C', '#000000', 20, 'FBS', 6, 2, 4, 1),
    ('Texas Tech', 'TTU', 'Red Raiders', 'Big 12', '#CC0000', '#000000', 23, 'FBS', 5, 3, 3, 2),
    ('Oklahoma', 'OU', 'Sooners', 'SEC', '#841617', '#FDF9D8', 25, 'FBS', 5, 4, 1, 4),
    ('USC', 'USC', 'Trojans', 'Big Ten', '#990000', '#FFC72C', None, 'FBS', 4, 4, 2, 4),
    ('Nebraska', 'NEB', 'Cornhuskers', 'Big Ten', '#E41C38', '#FDF2D9', None, 'FBS', 5, 3, 2, 3),
    ('Florida State', 'FSU', 'Seminoles', 'ACC', '#782F40', '#CEB888', None, 'FBS', 1, 7, 1, 6),
]


class Command(BaseCommand):
    help = 'Seeds database with 12 realistic players (2027 draft class & active NFL veterans)'

    def handle(self, *args, **options):
        self.stdout.write("Seeding NFL teams...")
        teams_map = {}
        for abbr, city, name, conf, div, p_col, s_col, wins, losses, ties in NFL_TEAMS_DATA:
            team, _ = NFLTeam.objects.update_or_create(
                abbreviation=abbr,
                defaults={
                    'city': city,
                    'name': name,
                    'conference': conf,
                    'division': div,
                    'primary_color': p_col,
                    'secondary_color': s_col,
                    'wins': wins,
                    'losses': losses,
                    'ties': ties,
                }
            )
            teams_map[abbr] = team

        self.stdout.write("Seeding Colleges...")
        colleges_map = {}
        for name, abbr, mascot, conf, p_col, s_col, rank, div, wins, losses, conf_wins, conf_losses in COLLEGES_DATA:
            college, _ = College.objects.update_or_create(
                name=name,
                defaults={
                    'abbreviation': abbr,
                    'mascot': mascot,
                    'conference': conf,
                    'primary_color': p_col,
                    'secondary_color': s_col,
                    'rank': rank,
                    'division': div,
                    'wins': wins,
                    'losses': losses,
                    'conference_wins': conf_wins,
                    'conference_losses': conf_losses,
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

        # ---------------------------------------------------------
        # Seed NFL Games (Marquee Upcoming, Regular & Playoff Games)
        # ---------------------------------------------------------
        self.stdout.write("Seeding NFL games...")
        NFLGame.objects.all().delete()
        nfl_games = [
            # Active In-Progress Game (Thursday Night Football Oct 29, 2026)
            NFLGame(away_team=teams_map['TB'], home_team=teams_map['ATL'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 10, 29), game_time='Thu 8:15 PM', date_time=datetime.datetime(2026, 10, 29, 20, 15), status=GameStatus.IN_PROGRESS, stadium='Mercedes-Benz Stadium', tv_network='Prime Video', overview='Thursday Night Football: NFC South shootout in Atlanta (Live 3Q 8:45)', is_marquee=False, home_score=21, away_score=17),
            # Upcoming Regular Season Games (Week 8)
            NFLGame(away_team=teams_map['CHI'], home_team=teams_map['GB'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 1:00 PM', date_time=datetime.datetime(2026, 11, 1, 13, 0), status=GameStatus.SCHEDULED, stadium='Lambeau Field', tv_network='FOX', overview='Historic Rivalry • Caleb Williams on road at Lambeau', is_marquee=True),
            NFLGame(away_team=teams_map['DET'], home_team=teams_map['MIN'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 1:00 PM', date_time=datetime.datetime(2026, 11, 1, 13, 0), status=GameStatus.SCHEDULED, stadium='U.S. Bank Stadium', tv_network='FOX', overview='NFC North Title Race • Justin Jefferson target share', is_marquee=False),
            NFLGame(away_team=teams_map['BUF'], home_team=teams_map['MIA'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 4:05 PM', date_time=datetime.datetime(2026, 11, 1, 16, 5), status=GameStatus.SCHEDULED, stadium='Hard Rock Stadium', tv_network='CBS', overview='AFC East Battle • Josh Allen aerial attack in Miami', is_marquee=False),
            NFLGame(away_team=teams_map['DAL'], home_team=teams_map['PHI'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 4:25 PM', date_time=datetime.datetime(2026, 11, 1, 16, 25), status=GameStatus.SCHEDULED, stadium='Lincoln Financial Field', tv_network='FOX', overview='NFC East Rivalry • Micah Parsons pass rush vs Eagles OL', is_marquee=True),
            NFLGame(away_team=teams_map['SF'], home_team=teams_map['LAR'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 4:25 PM', date_time=datetime.datetime(2026, 11, 1, 16, 25), status=GameStatus.SCHEDULED, stadium='SoFi Stadium', tv_network='FOX', overview='NFC West Heavyweight • Playoff positioning clash', is_marquee=False),
            NFLGame(away_team=teams_map['BAL'], home_team=teams_map['KC'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 1), game_time='Sun 8:20 PM', date_time=datetime.datetime(2026, 11, 1, 20, 20), status=GameStatus.SCHEDULED, stadium='GEHA Field at Arrowhead Stadium', tv_network='NBC', overview='MVP Showdown: Lamar Jackson vs. Patrick Mahomes', is_marquee=True),
            NFLGame(away_team=teams_map['CIN'], home_team=teams_map['PIT'], season=2026, week=8, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 11, 2), game_time='Mon 8:15 PM', date_time=datetime.datetime(2026, 11, 2, 20, 15), status=GameStatus.SCHEDULED, stadium='Acrisure Stadium', tv_network='ESPN', overview='AFC North Slugfest • Chase vs Porter Jr coverage battle', is_marquee=False),
            # Completed Regular Season Games (Week 7) with Full Team Stats
            NFLGame(away_team=teams_map['KC'], home_team=teams_map['SF'], season=2026, week=7, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 10, 25), game_time='Sun 4:25 PM', date_time=datetime.datetime(2026, 10, 25, 16, 25), status=GameStatus.FINAL, stadium="Levi's Stadium", tv_network='FOX', overview='Super Bowl rematch: Chiefs pull away in second half', is_marquee=False, home_score=18, away_score=28, home_passing_yards=215, away_passing_yards=275, home_rushing_yards=85, away_rushing_yards=130, home_total_yards=300, away_total_yards=405, home_turnovers=3, away_turnovers=1, home_first_downs=17, away_first_downs=24, home_possession_time='26:15', away_possession_time='33:45'),
            NFLGame(away_team=teams_map['BAL'], home_team=teams_map['DAL'], season=2026, week=7, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2026, 10, 25), game_time='Sun 1:00 PM', date_time=datetime.datetime(2026, 10, 25, 13, 0), status=GameStatus.FINAL, stadium='AT&T Stadium', tv_network='FOX', overview='Ravens ground-and-pound controls clock in Dallas', is_marquee=False, home_score=24, away_score=31, home_passing_yards=360, away_passing_yards=240, home_rushing_yards=75, away_rushing_yards=265, home_total_yards=435, away_total_yards=505, home_turnovers=1, away_turnovers=0, home_first_downs=23, away_first_downs=26, home_possession_time='27:40', away_possession_time='32:20'),
            # Sample Playoff Game: Divisional & Super Bowl
            NFLGame(away_team=teams_map['GB'], home_team=teams_map['SF'], season=2025, week=20, season_type=NFLSeasonType.DIVISIONAL, game_date=datetime.date(2025, 1, 18), game_time='Sat 8:15 PM', date_time=datetime.datetime(2025, 1, 18, 20, 15), status=GameStatus.FINAL, stadium="Levi's Stadium", tv_network='FOX', overview='NFC Divisional Playoff: 49ers rally past Packers in fourth quarter', is_marquee=False, home_score=24, away_score=21, home_passing_yards=252, away_passing_yards=194, home_rushing_yards=111, away_rushing_yards=136, home_total_yards=363, away_total_yards=330, home_turnovers=0, away_turnovers=2, home_first_downs=21, away_first_downs=19, home_possession_time='30:45', away_possession_time='29:15'),
            NFLGame(away_team=teams_map['SF'], home_team=teams_map['KC'], season=2025, week=22, season_type=NFLSeasonType.SUPER_BOWL, game_date=datetime.date(2025, 2, 9), game_time='Sun 6:30 PM', date_time=datetime.datetime(2025, 2, 9, 18, 30), status=GameStatus.FINAL, stadium='Allegiant Stadium', tv_network='CBS', overview='Super Bowl LVIII: Mahomes leads walk-off overtime touchdown drive', is_marquee=False, home_score=25, away_score=22, home_passing_yards=333, away_passing_yards=255, home_rushing_yards=130, away_rushing_yards=110, home_total_yards=463, away_total_yards=365, home_turnovers=1, away_turnovers=2, home_first_downs=24, away_first_downs=19, home_possession_time='40:27', away_possession_time='34:11'),
            # Past Season Games (2024 Season Kickoff)
            NFLGame(away_team=teams_map['BAL'], home_team=teams_map['KC'], season=2024, week=1, season_type=NFLSeasonType.REGULAR, game_date=datetime.date(2024, 9, 5), game_time='Thu 8:20 PM', date_time=datetime.datetime(2024, 9, 5, 20, 20), status=GameStatus.FINAL, stadium='GEHA Field at Arrowhead Stadium', tv_network='NBC', overview='2024 Season Opener: Chiefs hold off Ravens as toe-boundary review upholds final play', is_marquee=False, home_score=27, away_score=20, home_passing_yards=291, away_passing_yards=273, home_rushing_yards=72, away_rushing_yards=185, home_total_yards=353, away_total_yards=452, home_turnovers=1, away_turnovers=1, home_first_downs=17, away_first_downs=25, home_possession_time='26:24', away_possession_time='33:36'),
        ]
        NFLGame.objects.bulk_create(nfl_games)

        # ---------------------------------------------------------
        # Seed College Games (Marquee Upcoming & Completed with Stats)
        # ---------------------------------------------------------
        self.stdout.write("Seeding College games...")
        CollegeGame.objects.all().delete()
        college_games = [
            # Active In-Progress Game (Thursday Night Football Oct 29, 2026)
            CollegeGame(away_team=colleges_map['Colorado'], home_team=colleges_map['Texas Tech'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 29), game_time='Thu 7:30 PM', date_time=datetime.datetime(2026, 10, 29, 19, 30), status=GameStatus.IN_PROGRESS, away_rank=20, home_rank=23, stadium='Jones AT&T Stadium', tv_network='ESPN', overview='Thursday Night Big 12 Battle: Travis Hunter two-way showcase in Lubbock (Live 2Q 4:12)', is_marquee=False, home_score=14, away_score=17),
            # Upcoming Regular Season Games (Week 9)
            CollegeGame(away_team=colleges_map['Ohio State'], home_team=colleges_map['Penn State'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 12:00 PM', date_time=datetime.datetime(2026, 10, 31, 12, 0), status=GameStatus.SCHEDULED, stadium='Beaver Stadium', tv_network='FOX', away_rank=2, home_rank=5, overview='Jeremiah Smith (#1 WR) vs. elite Big Ten secondary in top-5 clash', is_marquee=True),
            CollegeGame(away_team=colleges_map['Texas'], home_team=colleges_map['Georgia'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 3:30 PM', date_time=datetime.datetime(2026, 10, 31, 15, 30), status=GameStatus.SCHEDULED, stadium='Sanford Stadium', tv_network='CBS', away_rank=1, home_rank=4, overview='Colin Simmons (#1 EDGE) SEC trench showcase between title favorites', is_marquee=True),
            CollegeGame(away_team=colleges_map['Nebraska'], home_team=colleges_map['Michigan'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 3:30 PM', date_time=datetime.datetime(2026, 10, 31, 15, 30), status=GameStatus.SCHEDULED, stadium='Michigan Stadium', tv_network='CBS', away_rank=None, home_rank=14, overview='Dylan Raiola (QB) road test against aggressive Wolverines defensive front', is_marquee=False),
            CollegeGame(away_team=colleges_map['Tennessee'], home_team=colleges_map['Ole Miss'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 3:30 PM', date_time=datetime.datetime(2026, 10, 31, 15, 30), status=GameStatus.SCHEDULED, stadium='Vaught-Hemingway Stadium', tv_network='ESPN', away_rank=6, home_rank=9, overview='SEC Explosive Matchup • Downfield vertical pass schemes & secondary depth', is_marquee=False),
            CollegeGame(away_team=colleges_map['Clemson'], home_team=colleges_map['Florida State'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 7:00 PM', date_time=datetime.datetime(2026, 10, 31, 19, 0), status=GameStatus.SCHEDULED, stadium='Doak Campbell Stadium', tv_network='ABC', away_rank=7, home_rank=15, overview='ACC Championship Battle • Defensive speed vs perimeter playmakers', is_marquee=False),
            CollegeGame(away_team=colleges_map['Alabama'], home_team=colleges_map['LSU'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 7:30 PM', date_time=datetime.datetime(2026, 10, 31, 19, 30), status=GameStatus.SCHEDULED, stadium='Tiger Stadium', tv_network='ESPN', away_rank=8, home_rank=12, overview='Ryan Williams (WR) deep-threat battle in Death Valley under the lights', is_marquee=True),
            CollegeGame(away_team=colleges_map['Notre Dame'], home_team=colleges_map['USC'], season=2026, week=9, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 31), game_time='Sat 8:00 PM', date_time=datetime.datetime(2026, 10, 31, 20, 0), status=GameStatus.SCHEDULED, stadium='Los Angeles Memorial Coliseum', tv_network='NBC', away_rank=None, home_rank=10, overview='Historic Intersection • Cross-country prospect showcase in Los Angeles', is_marquee=False),
            # Completed Regular Season Games (Week 8) with Full Team Stats
            CollegeGame(away_team=colleges_map['Oregon'], home_team=colleges_map['Ohio State'], season=2026, week=8, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 24), game_time='Sat 7:30 PM', date_time=datetime.datetime(2026, 10, 24, 19, 30), status=GameStatus.FINAL, stadium='Ohio Stadium', tv_network='NBC', away_rank=3, home_rank=2, overview='Instant classic: Oregon edges Ohio State 32-31 (Jeremiah Smith 100+ yds)', is_marquee=False, home_score=31, away_score=32, home_passing_yards=326, away_passing_yards=341, home_rushing_yards=141, away_rushing_yards=155, home_total_yards=467, away_total_yards=496, home_turnovers=1, away_turnovers=0, home_first_downs=24, away_first_downs=25, home_possession_time='29:45', away_possession_time='30:15'),
            CollegeGame(away_team=colleges_map['Texas'], home_team=colleges_map['Oklahoma'], season=2026, week=8, season_type=CollegeSeasonType.REGULAR, game_date=datetime.date(2026, 10, 24), game_time='Sat 3:30 PM', date_time=datetime.datetime(2026, 10, 24, 15, 30), status=GameStatus.FINAL, stadium='Cotton Bowl', tv_network='ABC', away_rank=1, home_rank=18, overview='Red River Rivalry: Longhorns dominate Sooners 34-3 (Colin Simmons 2 sacks)', is_marquee=False, home_score=3, away_score=34, home_passing_yards=148, away_passing_yards=295, home_rushing_yards=89, away_rushing_yards=177, home_total_yards=237, away_total_yards=472, home_turnovers=2, away_turnovers=1, home_first_downs=13, away_first_downs=26, home_possession_time='24:10', away_possession_time='35:50'),
            # Sample Playoff Game: CFP National Championship
            CollegeGame(away_team=colleges_map['Alabama'], home_team=colleges_map['Georgia'], season=2025, week=16, season_type=CollegeSeasonType.NATIONAL_CHAMP, game_date=datetime.date(2025, 1, 20), game_time='Mon 7:30 PM', date_time=datetime.datetime(2025, 1, 20, 19, 30), status=GameStatus.FINAL, stadium='Mercedes-Benz Stadium', tv_network='ESPN', away_rank=4, home_rank=1, overview='CFP National Championship Game: Georgia holds off Alabama in fourth quarter', is_marquee=False, home_score=33, away_score=27, home_passing_yards=285, away_passing_yards=262, home_rushing_yards=145, away_rushing_yards=115, home_total_yards=430, away_total_yards=377, home_turnovers=0, away_turnovers=2, home_first_downs=23, away_first_downs=20, home_possession_time='32:10', away_possession_time='27:50'),
            # Past Season Game (2024 CFP Semifinal / Rose Bowl)
            CollegeGame(away_team=colleges_map['Michigan'], home_team=colleges_map['Alabama'], season=2024, week=15, season_type=CollegeSeasonType.CFP_SEMI, game_date=datetime.date(2024, 1, 1), game_time='Mon 5:00 PM', date_time=datetime.datetime(2024, 1, 1, 17, 0), status=GameStatus.FINAL, stadium='Rose Bowl', tv_network='ESPN', away_rank=1, home_rank=4, overview='2024 Rose Bowl (CFP Semifinal): Michigan outlasts Alabama in overtime thriller', is_marquee=False, home_score=20, away_score=27, home_passing_yards=116, away_passing_yards=214, home_rushing_yards=172, away_rushing_yards=130, home_total_yards=288, away_total_yards=344, home_turnovers=1, away_turnovers=1, home_first_downs=17, away_first_downs=19, home_possession_time='28:41', away_possession_time='31:19'),
        ]
        CollegeGame.objects.bulk_create(college_games)

        # ---------------------------------------------------------
        # Seed Articles (Deep Dives, Visualizations & Film Studies)
        # ---------------------------------------------------------
        self.stdout.write("Seeding articles & analytical deep dives...")
        Article.objects.all().delete()
        articles = [
            Article(
                title="Inside Andy Reid's 2026 Passing Offense: How Patrick Mahomes Manipulates Two-High Shells",
                slug='mahomes-chiefs-2026-passing-offense-film-study',
                category='Chiefs Film Room & Scheme Analysis',
                badge_color='red',
                published_date=datetime.date(2026, 10, 29),
                read_time='6 min read',
                summary="A deep dive into Kansas City's red-zone spacing, Patrick Mahomes' pre-snap diagnostics, and how the Chiefs generate explosive play efficiency against split-safety coverages in 2026.",
                content="Detailed film study breaking down mesh concepts, backside digs, and Mahomes' pocket mobility navigating interior pressure against AFC West opponents.",
                graphic_type='Interactive Quarterback Pass Location & EPA by Coverage Scatter Plot',
                call_to_action='Read Chiefs Film Study →',
                nfl_team=teams_map.get('KC'),
                college=None,
                player=p12 # Patrick Mahomes
            ),
            Article(
                title='2027 WR Separation vs. Contested Catch Rate',
                slug='2027-wr-separation-contested-catch-rate',
                category='Interactive D3 Chart',
                badge_color='emerald',
                published_date=datetime.date(2026, 10, 28),
                read_time='5 min read',
                summary='An interactive scatter plot tracking Jeremiah Smith and Ryan Williams across true separation yards, route depth, and third-down target efficiency against Power 4 coverage schemes.',
                content='Analyzing true separation rate against press-man vs off-zone coverage across 12 games of collegiate charting data.',
                graphic_type='Interactive Scatter Plot Graphic Placeholder',
                call_to_action='Explore Chart →',
                nfl_team=None,
                college=colleges_map.get('Ohio State'),
                player=p1 # Jeremiah Smith
            ),
            Article(
                title='The 2027 Salary Cap Cliff: Which Contenders Face Dead Money Traps?',
                slug='2027-salary-cap-cliff-dead-money-traps',
                category='Cap Simulation Model',
                badge_color='purple',
                published_date=datetime.date(2026, 10, 26),
                read_time='8 min read',
                summary='Visualizing void year rollovers, restructure penalties, and franchise tag projections for Dallas, Kansas City, and Baltimore ahead of the upcoming free agency market.',
                content='Comprehensive multi-team financial modeling of top salary cap obligations, restructure levers, and dead cap acceleration.',
                graphic_type='Stacked Bar Chart of Cap Obligations & Dead Money',
                call_to_action='Read Analysis →',
                nfl_team=teams_map.get('KC'),
                college=None,
                player=None
            ),
            Article(
                title='Bend & Burst: Comparing Colin Simmons to Micah Parsons at Age 20',
                slug='simmons-parsons-athletic-testing-comparison',
                category='Athletic Testing Breakdown',
                badge_color='blue',
                published_date=datetime.date(2026, 10, 24),
                read_time='4 min read',
                summary='A deep-dive radar chart comparing 10-yard splits, 3-cone flexibility, and Relative Athletic Score (RAS) projections between Texas edge phenom Colin Simmons and NFL All-Pro Micah Parsons.',
                content='Testing comparisons across explosive burst, bend through the arc, and pass-rush win rate at 20 years old.',
                graphic_type='Radar Chart Comparison: 9.55 vs 9.88 RAS',
                call_to_action='View Radar Chart →',
                nfl_team=teams_map.get('DAL'),
                college=colleges_map.get('Texas'),
                player=p4 # Colin Simmons
            ),
        ]
        Article.objects.bulk_create(articles)

        self.stdout.write(self.style.SUCCESS("Successfully seeded 13 players, 18 NFL/College games, 4 articles & team stats!"))
