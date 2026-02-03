import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_scorers(top_scorers):
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_scorers.values, y=top_scorers.index)
    plt.title("Top Run Scorers in IPL")
    plt.xlabel("Runs")
    plt.ylabel("Player")
    plt.tight_layout()
    plt.savefig("outputs/plots/top_scorers.png")
    plt.show()

def plot_team_win_rates(win_rates):
    plt.figure(figsize=(10,6))
    win_rates.plot(kind='bar')
    plt.title("Team Win Rates")
    plt.ylabel("Win %")
    plt.tight_layout()
    plt.savefig("outputs/plots/team_win_rates.png")
    plt.show()
