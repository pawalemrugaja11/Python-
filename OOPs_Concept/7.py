class Employee:
    company = "TCS"

    def __init__(self, name):
        self.name = name

e1 = Employee("Amit")
e2 = Employee("Rahul")

print(e1.name)
print(e2.name)
print(Employee.company)
