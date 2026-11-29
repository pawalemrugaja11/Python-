class Bank:
    def __init__(self):
        self.__balance = 0

    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance

    def get_balance(self):
        return self.__balance


b = Bank()
b.set_balance(5000)
print("Balance:", b.get_balance())
