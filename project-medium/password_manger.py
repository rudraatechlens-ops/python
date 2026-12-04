#Create a Password Manager 
import cryptography

def main():
  print("Welcome to the Password Manager!")
  master_password = input("Enter your master password: ")
  password_manager()

def view_passwords():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user, password = data.split("|")
            print(f"User: {user} | Password: {password}")

def add_password():
    user = input("Enter username: ")
    password = input("Enter password: ")
    with open("passwords.txt", "a") as f:
        f.write(f"{user}|{password}\n")

def password_manager():
    while True:
        option = input("Would you like to add a new password or view existing ones (view, add), or quit (q)? ").lower()
        if option == "q":
            break 
        if option == "view":
            view_passwords()  
        elif option == "add":
            add_password()   

if __name__ == "__main__":
  main()