# Number guessing game 
import random
# quit() this a python Built_in function to quit the program

#User input for range of Guess number eg.(0 to 10,50,100 .etc)
select_end_range = input("Enter a number ")

#Check select_end_range is digit and then convert it into in interger
if select_end_range.isdigit():
  select_end_range = int(select_end_range)

  if select_end_range <= 0:
    print("End range doesn't be 0")
    quit()
else:
  print("Try to enter Digit Next time")
  quit()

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
    print("Try to enter Digit Next time")
    continue
  
  if user_guess == number:
    print(f"\nYou win\nTotal Guesses is {count} ")
    break
  elif user_guess > number:
    print("Guess lower digit") 
  else:
    print("Guess bigger digit")  

