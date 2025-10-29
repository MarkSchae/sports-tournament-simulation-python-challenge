# Sports Tournament Simulation

This project simulates a **single-elimination sports tournament** using team ratings to determine probabilistic outcomes. The program runs multiple simulations to estimate each team’s chance of winning the tournament.

---

## Overview

The simulation is based on team ratings (similar to Elo ratings) to calculate the probability that one team will beat another. By running the tournament multiple times, the program can provide an estimate of the chances that each team will win.

Key features:

* Single-elimination tournament simulation.
* Probabilistic outcomes based on team ratings.
* Multiple simulations to estimate win probabilities.
* Reads input data from a CSV file.

---

## Input

The program expects a CSV file with the following format:

```csv
team,rating
Team A,900
Team B,850
Team C,1200
Team D,1000
```

* **team**: Name of the team.
* **rating**: Numerical rating representing team strength (higher is stronger).

Usage:

```bash
python tournament.py FILENAME
```

Example:

```bash
python tournament.py teams.csv
```

---

## How It Works

1. **Read Teams:**
   The program reads teams and ratings from the CSV file into memory as a list of dictionaries.

2. **Simulate Games:**
   Each game outcome is determined probabilistically using team ratings:

   ```
   probability_team1_wins = 1 / (1 + 10 ** ((rating2 - rating1) / 600))
   ```

   A random number determines the winner based on this probability.

3. **Simulate Rounds:**
   Teams are paired for matches. Winners advance to the next round.

4. **Simulate Tournament:**
   Rounds repeat until a single winner is determined.

5. **Run Multiple Simulations:**
   The tournament is simulated `N` times (default 1000) to estimate each team’s chance of winning.

6. **Output:**
   The program prints each team’s estimated probability of winning:

   ```
   Team A: 42.3% chance of winning
   Team C: 35.6% chance of winning
   Team B: 12.1% chance of winning
   Team D: 10.0% chance of winning
   ```

---

## Implementation Details

* **Language:** Python
* **Libraries:** `csv`, `sys`, `random`
* **Functions:**

  * `simulate_game(team1, team2)`: Simulates a single game based on ratings.
  * `simulate_round(teams)`: Simulates a single round of the tournament.
  * `simulate_tournament(teams)`: Simulates the entire tournament and returns the winning team.
* **Simulation Count (`N`)**: Adjustable; default is 1000. More simulations give a more accurate probability distribution.

---

## Notes

* This project was developed as a **CS50 Python challenge**.
* The program demonstrates key Python concepts: lists, dictionaries, loops, conditionals, and probabilistic simulations.
* The tournament uses a **fair, single-elimination model**, while allowing outcomes to be influenced by team ratings.

