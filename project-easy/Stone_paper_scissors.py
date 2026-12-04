# Stone Paper Scissors Game
import random
print("STONE PAPER SCISSOR")
computer_moves = ["Stone","Paper","Scissor"]

computer_move = random.choice(computer_moves)
round = int(input("How Many round: "))
score = 0
comp_score = 0
i = 0

while True:
  i += 1
  user_pick = input(f"Pick your move/Enter Q to quit, round {i}: ").strip().title()

  if user_pick == "Q":
    break

  if user_pick not in computer_moves:
    print(f"Invalid Move {user_pick}")
    continue

  if user_pick == computer_move:
    print(f"Computer Move {computer_move}\nDRAW!")
  elif user_pick == "Stone" and computer_move == "Scissor":
    print(f"Computer Move {computer_move}\nYour YOU WIN!")
    score +=1 
  elif user_pick == "Paper" and computer_move == "Stone":
    print(f"Computer Move {computer_move}\nYOU WIN!")
    score +=1 
  elif user_pick == "Scissor" and computer_move == "Paper" :
    print(f"Computer Move {computer_move}\nYOU WIN!")
    score +=1 
  else:
    print(f"Computer Move {computer_move}\nYOU LOSE!")
    comp_score +=1

print(f"Your Score {score} and Computer Score {comp_score}")
