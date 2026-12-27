import random

class Account:
    def transaction(self):
        tid = random.randint(1000, 9999)
        print("Transaction ID:", tid)


a1 = Account()
a1.transaction()
