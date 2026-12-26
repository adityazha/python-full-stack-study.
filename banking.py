import logging

logging.basicConfig(
    filename=f"bank.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

balance = 5000

def deposit(amount):
    global balance

    if amount <= 0:
        raise ValueError(f"Deposit amount must be positive")

    balance += amount
    logging.info(f"Deposit successful")
    return balance


def withdraw(amount):
    global balance

    if amount <= 0:
        raise ValueError(f"Withdrawal amount must be positive")

    if amount > balance:
        raise ValueError(f"Insufficient balance")

    balance -= amount
    logging.info(f"Withdrawal successful")
    return balance
def main():

    user = int(input(
        f"chose what you want\n" \
        f"1. to withdraw\n" \
        f"2. for Deposit\n"
        f"Enter your choise: "
    ))
    
    
    if user == 1:
        amount = float(input(f"Chose an Amount to withdraw:"))
        withdraw(amount)
    elif user == 2:
        amount = float(input(f"Chose an Amount to deposit:",))
        deposit(amount)
    else:
        raise ValueError(f"invalid Transaction input")

    print(f"transaction complete, thank you!")


try:
    main()

except ValueError as error:
    logging.exception(f"Transaction failed")
    print(f"Transaction failed:", error)

print(f"Current balance:", balance)