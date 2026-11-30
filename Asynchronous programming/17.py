class Patient:
    def __init__(self, name):
        self.name = name
        self.__age = 0

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")

    def get_age(self):
        return self.__age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.get_age())

p1 = Patient("Rahul")
p1.set_age(25)
p1.display()
