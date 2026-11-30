class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance.")

    return print(balance - amount)

try:
    balance = withdraw(5000, 1000)

except InsufficientBalanceError as error:
    print(error)