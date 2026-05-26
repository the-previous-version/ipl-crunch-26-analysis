import os
import json
import pandas as pd

folder_path = r"C:\Users\shaja\OneDrive\Pictures\Desktop\IPL PROJECT\ipl_json"

match_data = []

files = os.listdir(folder_path)

for file in files:
    if file.endswith(".json"):

        file_path = os.path.join(folder_path, file)

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

            try:
                toss_winner = data['info']['toss']['winner']
                match_winner = data['info']['outcome']['winner']

                match_data.append({
                    'toss_winner': toss_winner,
                    'match_winner': match_winner
                })

            except:
                pass

df = pd.DataFrame(match_data)

print(df.head())
print("Total Matches:", len(df))
df['toss_match_same'] = df['toss_winner'] == df['match_winner']

toss_win_percentage = df['toss_match_same'].mean() * 100

print("\nTeams winning toss and match:")
print(round(toss_win_percentage, 2), "%")
import matplotlib.pyplot as plt

labels = ['Toss Winner Won', 'Toss Winner Lost']
values = [toss_win_percentage, 100 - toss_win_percentage]

plt.bar(labels, values)

plt.title("Toss Impact on Match Result")
plt.ylabel("Percentage")

plt.savefig("toss_impact_chart.png")

print("\nChart saved successfully!")
phase_data = []

for file in files:
    if file.endswith(".json"):

        file_path = os.path.join(folder_path, file)

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

            try:
                winner = data['info']['outcome']['winner']

                innings = data['innings']

                for inning in innings:

                    team = inning['team']

                    for over in inning['overs']:

                        over_num = over['over']

                        total_runs = 0

                        for delivery in over['deliveries']:
                            total_runs += delivery['runs']['total']

                        if over_num <= 5:
                            phase = "Powerplay"
                        elif over_num <= 14:
                            phase = "Middle"
                        else:
                            phase = "Death"

                        result = "Winner" if team == winner else "Loser"

                        phase_data.append({
                            'phase': phase,
                            'runs': total_runs,
                            'result': result
                        })

            except:
                pass

phase_df = pd.DataFrame(phase_data)

print(phase_df.head())
phase_summary = phase_df.groupby(['phase', 'result'])['runs'].mean().reset_index()

print("\nAverage Runs Per Phase:")
print(phase_summary)
winner_data = phase_summary[phase_summary['result'] == 'Winner']
loser_data = phase_summary[phase_summary['result'] == 'Loser']

phases = ['Powerplay', 'Middle', 'Death']

winner_runs = winner_data['runs']
loser_runs = loser_data['runs']

x = range(len(phases))

plt.figure(figsize=(8,5))

plt.bar(x, winner_runs, width=0.4, label='Winner')
plt.bar([i + 0.4 for i in x], loser_runs, width=0.4, label='Loser')

plt.xticks([i + 0.2 for i in x], phases)

plt.ylabel("Average Runs")
plt.title("Average Runs by Match Phase")

plt.legend()

plt.savefig("phase_comparison_chart.png")

print("\nPhase comparison chart saved!")
batting_data = []
bowling_data = []

for file in files:
    if file.endswith(".json"):

        file_path = os.path.join(folder_path, file)

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

            try:
                innings = data['innings']

                for inning in innings:

                    for over in inning['overs']:

                        for delivery in over['deliveries']:

                            batter = delivery['batter']
                            bowler = delivery['bowler']

                            runs = delivery['runs']['batter']

                            batting_data.append({
                                'batter': batter,
                                'runs': runs
                            })

                            if 'wickets' in delivery:

                                for wicket in delivery['wickets']:

                                    player_out = wicket['player_out']

                                    bowling_data.append({
                                        'bowler': bowler,
                                        'wicket': 1
                                    })

            except:
                pass

bat_df = pd.DataFrame(batting_data)
bowl_df = pd.DataFrame(bowling_data)

top_batters = bat_df.groupby('batter')['runs'].sum().sort_values(ascending=False).head(5)

top_bowlers = bowl_df.groupby('bowler')['wicket'].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Batters:")
print(top_batters)

print("\nTop 5 Bowlers:")
print(top_bowlers)