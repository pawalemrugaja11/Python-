import datetime

class Account:
    def deposit(self, amount):
        print("Amount:", amount)
        print("Date:", datetime.datetime.now())


a1 = Account()
a1.deposit(1000)
