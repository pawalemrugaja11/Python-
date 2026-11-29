class Person:
    def __init__(self):
        self.__age = 0

    def set_age(self, age):
        if age >= 1 and age <= 100:
            self.__age = age
        else:
            print("Invalid age")

    def get_age(self):
        return self.__age


p = Person()
p.set_age(20)
print("Age:", p.get_age())
