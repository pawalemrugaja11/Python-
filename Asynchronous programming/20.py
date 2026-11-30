class Employee:
    def __init__(self, eid, name, salary):
        self.eid = eid
        self.name = name
        self.salary = salary

    def display(self):
        print("ID:", self.eid)
        print("Name:", self.name)
        print("Salary:", self.salary)

class EmployeeManagement:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        for employee in self.employees:
            employee.display()
            print("----------------")

em = EmployeeManagement()

e1 = Employee(101, "Rahul", 25000)
e2 = Employee(102, "Priya", 30000)
e3 = Employee(103, "Amit", 28000)

em.add_employee(e1)
em.add_employee(e2)
em.add_employee(e3)

em.display_employees()
