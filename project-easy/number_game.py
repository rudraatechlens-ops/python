# NUmber guessing game 
import random


select_end_range = input("Enter a number ")

if select_end_range.isdigit():
  select_end_range = int(select_end_range)

  if select_end_range <= 0:
    print("End range doesn't be 0")
    quit()
else:
  print("Try to enter Digit Next time")
  quit()

number = random.randint(0, select_end_range)
count = 0

while True:
  count += 1 
  user_guess = input("Guess the number: ") 
  if user_guess.isdigit():
    user_guess = int(user_guess)
  else:
    print("Try to enter Digit Next time")
    continue
  
  if user_guess == number:
    print(f"\nYou win\nTotal Guesses is {count} ")
    break
  elif user_guess > number:
    print("Guess lower digit") 
  else:
    print("Guess bigger digit")  

