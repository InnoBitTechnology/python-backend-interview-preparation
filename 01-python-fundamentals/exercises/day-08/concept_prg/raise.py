#RAISE: raise is used when you intentionally want to generate an exception because some condition is invalid.
'''
age = -5

if age < 0:
    raise ValueError("Age cannot be negative!")
'''

#EXAMPLE BELOW
def withdraw(balance, withdraw_amt):
    if withdraw_amt <= 0:
        raise ValueError("Withdraw amount must be positive!")
    if balance < withdraw_amt:
        raise ValueError("Insufficient Balance!")
    return balance-withdraw_amt

print(withdraw(100, 0000))
    