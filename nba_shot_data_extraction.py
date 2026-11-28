# NBA API : https://github.com/swar/nba_api

from nba_api.stats.endpoints import shotchartdetail
from nba_api.stats.static import players
import pandas as pd
import time

active_nba_player = players.get_active_players()

all_shots_df = pd.DataFrame()

for player in active_nba_player:
    player_id = player['id']
    player_name = player['full_name']

    try:
        shot_chart = shotchartdetail.ShotChartDetail(
            team_id=0,
            player_id=player_id,
            season_type_all_star="Regular Season",
            season_nullable="2023-24",
            context_measure_simple='FGA'
        ) 

        shot_chart_data = shot_chart.get_data_frames()[0]
        shot_chart_data['player_name'] = player_name

        all_shots_df = pd.concat([all_shots_df, shot_chart_data])
        print(f"{player_name} added")

        time.sleep(1)

    except Exception as e:
        print(f"Could not get data for {player_name} : {e}")

all_shots_df.to_csv("all_shots_df_2023_24.csv", index=False)

