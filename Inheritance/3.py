class Employee:
    def get_employee(self):
        self.name = "Rahul"
        self.basic = 20000

class Salary(Employee):
    def calculate(self):
        self.get_employee()
        hra = 5000
        da = 3000
        total = self.basic + hra + da

        print("Name:", self.name)
        print("Basic Salary:", self.basic)
        print("Total Salary:", total)

s = Salary()
s.calculate()
