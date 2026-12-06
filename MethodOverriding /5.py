class Shape:
    def area(self):
        print("Area of Shape")

class Rectangle(Shape):
    def area(self):
        print("Area:", 10 * 5)

obj = Rectangle()
obj.area()
