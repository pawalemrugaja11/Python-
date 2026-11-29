class Rectangle:
    def __init__(self):
        self.__length = 0
        self.__breadth = 0

    def set_length(self, length):
        self.__length = length

    def get_length(self):
        return self.__length

    def set_breadth(self, breadth):
        self.__breadth = breadth

    def get_breadth(self):
        return self.__breadth

    def area(self):
        return self.__length * self.__breadth


r = Rectangle()
r.set_length(10)
r.set_breadth(5)

print("Length:", r.get_length())
print("Breadth:", r.get_breadth())
print("Area:", r.area())
