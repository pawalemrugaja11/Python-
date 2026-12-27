class Account:
    def __init__(self, balance):
        self.balance = balance

    def display(self):
        print("Balance:", self.balance)


class Customer:
    def __init__(self, name, balance):
        self.name = name
        self.account = Account(balance)

    def show_details(self):
        print("Customer Name:", self.name)
        self.account.display()


c1 = Customer("Riya", 5000)
c1.show_details()
