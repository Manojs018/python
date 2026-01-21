class MinimumBalanceError(Exception):
    pass

class Account:
    AccNumber = 1001

    def __init__(self,name,balance = 1000):
        if balance < 1000:
            raise MinimumBalanceError("Account not be created")
        self.name = name
        self.AccountNumber = Account.AccNumber
        self.AccNumber += 1
        self.balance = balance

    def deposit(self,amt):
        self.balance += amt

    def withdraw(self,amt):
        if self.balance - amt < 1000:
            raise MinimumBalanceError("Ammount cannot be withdraw")
        self.balance -= amt

    def show_details(self):
        print("Name:",self.name)
        print("Account No:",self.AccountNumber)
        print("Balance:",self.balance)

    def withdraw1(self,amt2):
        if self.balance + amt2 > 2000:
            raise MinimumBalanceError("Ammount can be withdraw")
        self.balance += amt2


a1 = Account('Manoj',5000)
print(a1.show_details())
print('')
print(a1.deposit(3000))

    
