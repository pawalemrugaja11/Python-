class Employee:
    def salary(self):
        print("Basic Salary: 15000")

class Manager(Employee):
    def salary(self):
        print("Manager Salary: 40000")

obj = Manager()
obj.salary()
