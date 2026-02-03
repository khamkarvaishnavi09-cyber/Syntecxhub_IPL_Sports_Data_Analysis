import pandas as pd

def top_run_scorers(deliveries, top_n=10):
    return deliveries.groupby('batter')['batsman_runs'] \
                     .sum() \
                     .sort_values(ascending=False) \
                     .head(top_n)

def strike_rate(deliveries):
    balls = deliveries.groupby('batter').size()
    runs = deliveries.groupby('batter')['batsman_runs'].sum()
    sr = (runs / balls) * 100
    return sr.sort_values(ascending=False)

def team_win_rates(matches):
    wins = matches['winner'].value_counts()
    total = matches['team1'].value_counts() + matches['team2'].value_counts()
    win_rate = (wins / total) * 100
    return win_rate.dropna().sort_values(ascending=False)
