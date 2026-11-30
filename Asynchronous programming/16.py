class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def addition(self):
        print("Addition:", self.a + self.b)

    def subtraction(self):
        print("Subtraction:", self.a - self.b)

    def multiplication(self):
        print("Multiplication:", self.a * self.b)

    def division(self):
        if self.b != 0:
            print("Division:", self.a / self.b)
        else:
            print("Cannot divide by zero")

c1 = Calculator(20, 5)
c1.addition()
c1.subtraction()
c1.multiplication()
c1.division()
