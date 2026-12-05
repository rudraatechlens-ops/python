# Pig Game Implementation
# About the Game:
# Pig is a simple dice game where players take turns to roll a die. The goal is to reach a certain score (in this case, 40) before the other players. On each turn, a player can roll the die as many times as they want, adding the rolled number to their turn total. However, if they roll a 1, they lose all points for that turn and their turn ends. Players can choose to "hold" and add their turn total to their overall score instead of risking rolling a 1.

import random

def roll_dice():
    """Simulate rolling a six-sided die."""
    return random.randint(1, 6)

while True:
    num_players = input("How many players are playing? (2-4): ")
    if num_players.isdigit():
      num_players = int(num_players)
      if 2 <= num_players <= 4:
        break
      else:
        print("Please enter a number between 2 and 4.")  
    else:
         print("Invalid input. Please enter a number.")

max_score = 40
players_scores = [0 for _ in range(num_players)]  # or use [0] * num_players
print(players_scores)

while max(players_scores) < max_score:
  for player_idx in range(num_players):
    current_score = 0
    print(f"\nPlayer {player_idx + 1}'s turn. Current total score: {players_scores[player_idx]}\n")
    
    while True:
      choice = input(f"Player {player_idx + 1}, do you want to roll the dice? (y): ").lower()
      if choice != 'y':
        break
      roll = roll_dice()

      if roll == 1:
        print(f"Player {player_idx + 1} rolled a 1!\nTurn over, no points added.\n")
        current_score = 0
        break
      else:
        current_score += roll
        print("you rolled a", roll)

      print(f"Current score: {current_score}")

    players_scores[player_idx] += current_score
    print(f" Your total score is now: {players_scores[player_idx]}")

wins_score = max(players_scores)
winning_players = players_scores.index(wins_score)
print(f"\nPlayer {winning_players + 1} wins\nwith a score of {wins_score}!")