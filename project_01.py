MAX_LINES=3
MAX_BET=100
MIN_BET=1
ROWS=3
COLS=3
import random

symbol_count={
    "A":2,
    "B":4,
    "C":6,
    "D":8
}
matching_lines={
    "A | B | C": 3,
    "A | A | A": 5,
    "B | B | B": 4,
    "C | C | C": 3,
    "D | D | D": 2
}

def print_matching_lines():
    print("Matching lines and their payouts:")
    for line,amount in matching_lines.items():
        print(f"{line}: ${amount}")

def check_winnings(slots,lines,bet):
    wining=0
    for line in range(lines):
        symbol=slots[line][0]+" | "+slots[line][1]+" | "+slots[line][2]
        if symbol in matching_lines:
            wining+=matching_lines[symbol]*bet

    return wining

    
def get_slot_machine_spin(rows,cols,symbols):
    all_symbols=["empty"]
    for symbol,symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    slots=[[] for _ in range(rows)]

    for i in range (cols):
        temp_symbols=all_symbols[:]
        for j in range (rows):
            value=random.choice(temp_symbols)
            slots[j].append(value)
            temp_symbols.remove(value)
    
    return slots

def deposit():
    while True:
        amount=input("Enter amount to deposit: ")
        if amount.isdigit():
            amount=int(amount)
            if amount>0:
                break
            else:
                print("Amount must be greater than zero.")

        else:
            print("Invalid input. Please enter a numeric value.")
    
    return amount

def get_number_of_lines():
    while True:
        lines=input("Enter the number of lines to bet on (1-"+str(MAX_LINES)+"): ")
        if lines.isdigit():
            lines=int(lines)
            if lines>0 & lines<=MAX_LINES:
                break
            else:
                print("Lines must be greater than zero && less than "+str(MAX_LINES)+".")

        else:
            print("Invalid input. Please enter a numeric value.")
    
    return lines

def get_bet():
    while True:
        bet=input("Enter the bet amount per line: ")
        if bet.isdigit():
            bet=int(bet)
            if bet>=MIN_BET & bet<=MAX_BET:
                break
            else:
                print(f"Bet must be between {MIN_BET} and {MAX_BET}.")
        else:
            print("Invalid input. Please enter a numeric value.")
    
    return bet

def game(balance):
    lines=get_number_of_lines()
    while True:
        bet=get_bet()
        total_bet=bet*lines
        if total_bet>balance:
            print(f"You do not have enough balance to bet that amount. Your current balance is: ${balance}")
        else:
            break
    balance-=total_bet
    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to: ${total_bet}. Your current balance is: ${balance}")
    slots=get_slot_machine_spin(ROWS,COLS,symbol_count)
    for row in slots:
        print(" | ".join(row))
    winnings=check_winnings(slots,lines,bet)
    balance+=winnings
    print(f"You won: ${winnings}. Your current balance is: ${balance}")
    return balance


def main():
    print_matching_lines()
    balance=deposit()
    while True:
        print(f"Current balance is: ${balance}")
        answer=input("Press enter to play (q to quit).")
        if answer=="q":
            break
        elif balance==0:
            print("You have no more balance to play. Please deposit more money to continue playing.")
            balance+=deposit()
        else:
            balance=game(balance)
    

main()