class Account:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        self.__balance = amount


a1 = Account(5000)

print("Balance:", a1.get_balance())

a1.set_balance(7000)

print("Updated Balance:", a1.get_balance())
