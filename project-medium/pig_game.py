# Pig Game Implementation

import random

def roll_dice():
    """Simulate rolling a six-sided die."""
    return random.randint(1, 6)

while True:
    num_players = int(input("How many players are playing? (2-4): "))
    if num_players.isdigit():
      num_players = int(num_players)
      if 2 <= num_players <= 4:
        break
      else:
        print("Please enter a number between 2 and 4.")  
    else:
         print("Invalid input. Please enter a number.")

max_score = 50
players_scores = [0 for _ in range(num_players)]             