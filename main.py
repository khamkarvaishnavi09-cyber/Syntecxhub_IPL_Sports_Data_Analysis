from scripts.data_loader import load_matches, load_deliveries
from scripts.analysis import top_run_scorers, strike_rate, team_win_rates
from scripts.visualization import plot_top_scorers, plot_team_win_rates

# Load data
matches = load_matches("data/matches.csv")
deliveries = load_deliveries("data/deliveries.csv")

# Analysis
top_scorers = top_run_scorers(deliveries)
win_rates = team_win_rates(matches)

# Visualization
plot_top_scorers(top_scorers)
plot_team_win_rates(win_rates)

# Export insights
with open("outputs/insights.txt", "w") as f:
    f.write("Top Run Scorers:\n")
    f.write(top_scorers.to_string())
    f.write("\n\nTeam Win Rates:\n")
    f.write(win_rates.to_string())
