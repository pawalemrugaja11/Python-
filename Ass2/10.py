class Account:
    count = 0

    def __init__(self, name):
        self.name = name
        Account.count = Account.count + 1

    @classmethod
    def total_accounts(cls):
        print("Total Accounts:", cls.count)


a1 = Account("Riya")
a2 = Account("Priya")
a3 = Account("Siya")

Account.total_accounts()
