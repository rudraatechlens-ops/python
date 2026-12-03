#This is a basic level Quiz Game
print("Welcome to computer QUIZ by py Rudra ")

playing = input("You want to play Game YES/No: ").strip().lower()
if playing != 'yes' and playing != 'y':
  quit()

answer1 = input("What is the process of finding and fixing errors in code called? ").strip().lower()
if answer1 == "debugging":
  print("Correct!")
else:
  print("Incorrect")  

answer2 = input("What is a named storage location used to hold data in programming? ").strip().lower()
if answer2 == "variable":
  print("Correct!")
else:
  print("Incorrect")    

answer3 = input("What is a physical component of a computer called? ").strip().lower()
if answer3 == "hardware":
  print("Correct!")
else:
  print("Incorrect")  

answer4 = input("What is a flaw or error in a computer program called? ").strip().lower()
if answer4 == "bug":
  print("Correct!")
else:
  print("Incorrect")    

answer5 = input("What program translates source code into machine code all at once? ").strip().lower()
if answer5 == "compiler":
  print("Correct!")
else:
  print("Incorrect")      

answer6 = input("What does DNS stand for? ").strip().lower()
if answer6 == "domain naming system":
  print("Correct!")  
else:
  print("Incorrect")    

answer7 = input("What does CPU stand fot? ").strip().lower()
if answer6 == "central processing unit":
  print("Correct!")  
else:
  print("Incorrect")    

answer8 = input("What does RAM stand for? ").strip().lower()
if answer8 == "random access memory":
  print("Correct!")  
else:
  print("Incorrect")    

answer9 = input("What does HTTP stand for on the web? ").strip().lower()
if answer9 == "hyper text transfer protocol":
  print("Correct!")  
else:
  print("Incorrect")    

answer10 = input("How many bytes are in 1 kilobyte (KB) in binary terms? ").strip().lower()
if answer10 == "1024 bytes":
  print("Correct!")  
else:
  print("Incorrect")     