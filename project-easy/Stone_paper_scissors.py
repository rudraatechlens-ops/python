# Stone Paper Scissors Game
import random
print("STONE PAPER SCISSOR")
computer_moves = ["Stone","Paper","Scissor"]

computer_move = random.choice(computer_moves)
round = int(input("How Many round: "))
score = 0
comp_score = 0

for _ in range(1,round+1):
  user_pick = input("Pick your move and enter Q to quit: ").strip().title()

  if user_pick == "Q":
    break

  if user_pick == "Stone" and computer_move == "Scissor":
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU WIN!")
    score +=1 
  elif user_pick == "Paper" and computer_move == "Stone":
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU WIN!")
    score +=1 
  elif user_pick == "Scissor" and computer_move == "Paper" :
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU WIN!")
    score +=1 

  if user_pick == "Stone" and computer_move == "Paper":
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU LOSE!")
    comp_score += 1
  elif user_pick == "Paper" and computer_move == "Scissor":
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU LOSE!")
    comp_score += 1
  elif user_pick == "Scissor" and computer_move == "Stone":
    print(f"Computer Move {computer_move}\nYour Move {user_pick}\nYOU LOSE!")
    comp_score += 1

print(f"Your Score {score} and Computer Score {score}")


