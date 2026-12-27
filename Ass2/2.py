class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        self.balance = self.balance - amount
        print("Withdrawn:", amount)

    def display(self):
        print("Balance:", self.balance)


a1 = Account(5000)

a1.deposit(1000)
a1.withdraw(500)
a1.display()
