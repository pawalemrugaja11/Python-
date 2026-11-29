class Employee:
    def __init__(self):
        self.__name = ""
        self.__salary = 0

    def set_name(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def set_salary(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary


e = Employee()
e.set_name("Rahul")
e.set_salary(25000)

print("Name:", e.get_name())
print("Salary:", e.get_salary())
