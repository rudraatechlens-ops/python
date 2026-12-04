# Number guessing game is a simple game where the player has to guess a randomly generated number within a specified range. The player can select the range of numbers, and the program will provide feedback on whether the player's guess is too high or too low until they guess the correct number. The game also keeps track of the number of guesses taken by the player.
import random
# quit() this a python Built_in function to quit the program

def main():
  print("Welcome to Number Guessing Game")
  print("You have to guess the number between 0 to your selected range")
  print("You can select any range of number eg.(0 to 10,50,100 .etc)")
#User input for range of Guess number eg.(0 to 10,50,100 .etc)
  select_end_range = input("Enter the end range: ")
  check_range = is_digit(select_end_range)
  number_guessing_game(check_range)

#Check select_end_range is digit and then convert it into in interger
def is_digit(select_end_range):
  if select_end_range.isdigit():
    select_end_range = int(select_end_range)

    if select_end_range <= 0:
      print("End range doesn't be 0 \n")
      main()
  else:
    print("Try to enter Digit Next time \n")
    main()
    
  return select_end_range

def number_guessing_game(select_end_range):
  #genrate random number use of randint Function are provide by random package come with python
  number = random.randint(0, select_end_range)

  #Count number of guesses user take to guess number.
  count = 0

  #Run loop until user guess is Equal to random number 
  while True:
    count += 1 
  #Check select_end_range is digit and then convert it into in interger
    user_guess = input("Guess the number: ") 
    if user_guess.isdigit():
      user_guess = int(user_guess)
    else:
      print("Try to enter Digit Next time \n")
      continue
    
    if user_guess == number:
      print(f"\nYou win, system generated number was {number}\nTotal Guesses is {count} ")
      break
    elif user_guess > number:
      print("Guess lower digit") 
    else:
      print("Guess bigger digit")  

if __name__ == "__main__":
  main()