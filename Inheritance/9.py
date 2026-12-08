class Shape:
    def display(self):
        print("Area Calculation")

class Rectangle(Shape):
    def area(self):
        l = 10
        b = 5
        print("Rectangle Area:", l * b)

class Circle(Shape):
    def area(self):
        r = 7
        print("Circle Area:", 3.14 * r * r)

r = Rectangle()
r.display()
r.area()

c = Circle()
c.display()
c.area()
