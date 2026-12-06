#Timed math challenge
#About: This program generates a series of random math problems for the user to solve. The user is timed on how long it takes to complete the problems, and the program keeps track of how many incorrect answers were given.
import random
import time

OPERATORS = ['+', '-', '*']
MIN_VALUE = 3
MAX_VALUE = 12
NUM_QUESTIONS = 10

def generate_problem():
    num1 = random.randint(MIN_VALUE, MAX_VALUE)
    num2 = random.randint(MIN_VALUE, MAX_VALUE)
    operator = random.choice(OPERATORS)

    expression = f"{num1} {operator} {num2}"
    answer = eval(expression)
    return expression, answer


input("Press Enter to start: ")
print("------------------------------------------")
wrong = 0

start_time = time.time()
for i in range(NUM_QUESTIONS):
    expression, answer = generate_problem()
    guess = input(expression + " = ")

    while True: 
     if guess == str(answer):
        break 
     wrong += 1  

print("------------------------------------------")
end_time = time.time()
total_time = end_time - start_time
print(f"Time taken: {total_time:.2f} seconds")