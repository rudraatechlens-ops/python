# Stone Paper Scissors Game is a simple game where the player competes against the computer by choosing one of three options: Stone, Paper, or Scissors. The computer randomly selects its move, and the winner is determined based on the rules of the game: Stone beats Scissors, Scissors beats Paper, and Paper beats Stone. The game continues until the player decides to quit, and the final scores are displayed at the end.
import random
print("STONE PAPER SCISSORS GAME")
computer_moves = ["Stone","Paper","Scissors"]

computer_move = random.choice(computer_moves)
score = 0
comp_score = 0

while True:
  user_pick = input(f"Pick your move/Enter Q to quit: ").strip().title()

  if user_pick == "Q":
    break

  if user_pick not in computer_moves:
    print(f"Invalid Move {user_pick}")
    continue

  if user_pick == computer_move:
    print(f"Computer Move {computer_move}\nDRAW!")
  elif user_pick == "Stone" and computer_move == "Scissors":
    print(f"Computer Move {computer_move}\nYour YOU WIN!")
    score +=1 
  elif user_pick == "Paper" and computer_move == "Stone":
    print(f"Computer Move {computer_move}\nYOU WIN!")
    score +=1 
  elif user_pick == "Scissors" and computer_move == "Paper" :
    print(f"Computer Move {computer_move}\nYOU WIN!")
    score +=1 
  else:
    print(f"Computer Move {computer_move}\nYOU LOSE!")
    comp_score +=1

print(f"Your Score {score} and Computer Score {comp_score}")
