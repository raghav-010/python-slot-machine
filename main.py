import random

MAX_LINES = 3
MIN_BET = 1
MAX_BET = 100

ROWS = 3
COLS = 3

symbol_count = {
    "💎": 2,   # Diamond (Very Rare)
    "🍒": 4,   # Cherry
    "🍇": 5,   # Grapes
    "🍉": 6,   # Watermelon
    "🍍": 7,   # Pineapple
    "🍎": 8,   # Apple
    "🍋": 10   # Lemon (Most Common)
}

symbol_value = {
    "💎": 50,
    "🍒": 25,
    "🍇": 20,
    "🍉": 15,
    "🍍": 10,
    "🍎": 5,
    "🍋": 2
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_line = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_line.append(line + 1)

    return winnings, winning_line

def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns
    
def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end = " | ")
            else:
                print(column[row], end = "")

        print()


def deposit():
    while True:
        ammount = input("What would you like to deposit? $ ")
        if ammount.isdigit():
            ammount = int(ammount)
            if ammount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")

    return ammount

def get_number_of_lines():
    while True:
        lines = input("Kindly enter the enter the number of lines you want to bet from (1 - "+ str(MAX_LINES) + ") ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Please enter the number of lines within the limit")
        else:
            print("Please enter a valid number.")

    return lines 

def get_the_bet_amount():
    while True:
        ammount = input("What's the amount that you like to bet $ ")
        if ammount.isdigit():
            ammount = int(ammount)
            if MIN_BET <= ammount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} - ${MAX_BET}.")
        else:
            print("Please enter a valid number.")

    return ammount

def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_the_bet_amount()
        total_bet = bet * lines
        if total_bet > balance:
            print(f"Your balance is not enough, your current amount is ${balance} ")
        else:
            break

    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to : ${total_bet}")

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    winnings, winning_line = check_winnings(slots, lines, bet, symbol_value)
    print(f"You won ${winnings}.")
    print("You won on lines: ", *winning_line)
    return winnings -  total_bet

def main():

    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")

        if balance <= 0:
            print("You don't have enough balance to continue.")
            break

        choice = input("Press Enter to play (q to quit).")

        if choice == "q":
            break
        balance += spin(balance)

    print(f"You left with ${balance}")

main()