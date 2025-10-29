# Simulate a sports tournament

import csv
import sys
import random

# Number of simluations to run
N = 1000


def main():

    # Ensure correct usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python tournament.py FILENAME")

    teams = []
    # TODO: Read teams into memory from file
    # open the CSV file as read
    with open(sys.argv[1], "r") as file:
        #Opening the contents into a dictionary
        reader = csv.DictReader(file)
        #Iterating over the object and appending the rating into type int in the teams list
        for row in reader:
            row["rating"] = int(row["rating"])
            teams.append(row)



    counts = {}
    # TODO: Simulate N tournaments and keep track of win counts
    # Iterate 1000 times adding the number of wins for each team in the simulated tournament
    for i in range(N):
        winner = simulate_tournament(teams)
        # Checking if the winning team is in the dictionary (counts), if the team is in the dictionary add to the number of wins otherwise add the value of 1 win to the key(team name)
        if winner in counts:
            counts[winner] += 1
        else:
            counts[winner] = 1




    # Print each team's chances of winning, according to simulation
    for team in sorted(counts, key=lambda team: counts[team], reverse=True):
        print(f"{team}: {counts[team] * 100 / N:.1f}% chance of winning")


def simulate_game(team1, team2):
    """Simulate a game. Return True if team1 wins, False otherwise."""
    rating1 = team1["rating"]
    rating2 = team2["rating"]
    probability = 1 / (1 + 10 ** ((rating2 - rating1) / 600))
    return random.random() < probability


def simulate_round(teams):
    """Simulate a round. Return a list of winning teams."""
    winners = []

    # Simulate games for all pairs of teams
    for i in range(0, len(teams), 2):
        if simulate_game(teams[i], teams[i + 1]):
            winners.append(teams[i])
        else:
            winners.append(teams[i + 1])

    return winners


def simulate_tournament(teams):
    """Simulate a tournament. Return name of winning team."""
    # TODO
    winner = []
    if len(teams) == 2:
        winner = simulate_round(teams)
        return winner[0]["team"]

    # Iterate through the rounds by a factor of 2
    for i in range(len(teams) // 2):
        # Simulate each round using the winners from the previous round
        teams = simulate_round(teams)
        # Once there are only 2 teams left in the tournament, return the winner from that round
        if len(teams) == 2:
            winner = simulate_round(teams)
            # return only the name of the team that won
            return winner[0]["team"]


if __name__ == "__main__":
    main()
