#Slot Machine Game
MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

def main():
    balance = deposit()
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total = bet * lines
        if total > balance:
            print("Insufficient balance")
        else:
            break            

    print(f"{balance} deposited. You are betting ${bet} on {lines} lines. Your total bet is ${total}")

def deposit():
    while True:
        amount = input("Enter the amount you want to deposit: $ ")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            else:
                print("Amount must be greater than $0.")
        print("Please enter a valid amount.")

def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
        print("Please enter a valid number of lines.")

def get_bet():
    while True:
        amount = input("Enter the bet amount for each line $: ")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Bet amount must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print(f"Please enter a valid bet amount between ${MIN_BET} and ${MAX_BET}.")

    return amount





if __name__ == "__main__":
    main()

