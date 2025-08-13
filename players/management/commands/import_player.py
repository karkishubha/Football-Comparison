import os
import pandas as pd
from django.core.management.base import BaseCommand
from players.models import Player
from django.conf import settings

class Command(BaseCommand):
    help = 'Import players from CSV'

    def handle(self, *args, **kwargs):
        file_path = os.path.join(settings.BASE_DIR, 'data', 'database.csv')
        df = pd.read_csv(file_path)

        for _, row in df.iterrows():
            pass_completion = str(row['Pass Completion %']).replace(',', '.')
            try:
                pass_completion = float(pass_completion)
            except ValueError:
                pass_completion = 0

            Player.objects.create(
                name=row['Player'],
                team=row['Team'],
                number=row['#'],
                nation=row['Nation'],
                position=row['Position'],
                age=row['Age'],

                minutes=row['Minutes'],
                goals=row['Goals'],
                assists=row['Assists'],
                penalty_shoot_on_goal=row['Penalty Shoot on Goal'],
                penalty_shoot=row['Penalty Shoot'],
                total_shoot=row['Total Shoot'],
                shoot_on_target=row['Shoot on Target'],
                yellow_cards=row['Yellow Cards'],
                red_cards=row['Red Cards'],
                touches=row['Touches'],
                dribbles=row['Dribbles'],
                tackles=row['Tackles'],
                blocks=row['Blocks'],

                xg=row['Expected Goals (xG)'],
                npxg=row['Non-Penalty xG (npxG)'],
                xag=row['Expected Assists (xAG)'],
                shot_creating_actions=row['Shot-Creating Actions'],
                goal_creating_actions=row['Goal-Creating Actions'],
                passes_completed=row['Passes Completed'],
                passes_attempted=row['Passes Attempted'],
                pass_completion_pct=pass_completion,
                progressive_passes=row['Progressive Passes'],
                carries=row['Carries'],
                progressive_carries=row['Progressive Carries'],
                dribble_attempts=row['Dribble Attempts'],
                successful_dribbles=row['Successful Dribbles'],

                date=row['Date']
            )

        self.stdout.write(self.style.SUCCESS("Data imported successfully!"))
