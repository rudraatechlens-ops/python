# NUmber guessing game 
import random

number = random.randint(1, 100)
user_guess = 0
count = 1

while user_guess != number:

  try:
    user_guess = int(input("Guess number1 between 1 to 10: "))
  except ValueError:
    print("Guess must Be string") 

  if user_guess > number:
    print("Number doesn't > then 100") 
  elif user_guess == number:
    print(f"You win\nTotal Guesses is {count} ")
    break
  count += 1
