class AccountBalanceException(Exception):
    pass

balance = 10000

def withdraw(amount):
    global balance

    if balance - amount < 5000:
        raise AccountBalanceException("the minimum balance shuld be 5000")
    else:
        balance = balance - amount
        print("remaining balance is:",balance)


try:
    withdraw(5000)

except AccountBalanceException as e:
    print(e)