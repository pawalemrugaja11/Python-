class Bank:
    def interest(self):
        print("Interest rate: 4%")

class SBI(Bank):
    def interest(self):
        print("Interest rate: 7%")

obj = SBI()
obj.interest()
