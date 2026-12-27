class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Insufficient Balance")
        else:
            self.balance = self.balance - amount
            print("Withdraw Successful")


a1 = Account(5000)

try:
    a1.withdraw(6000)
except Exception as e:
    print(e)
