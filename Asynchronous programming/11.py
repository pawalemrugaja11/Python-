class Product:
    def __init__(self, pid, name, price, quantity):
        self.pid = pid
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity

    def display(self):
        print("Product ID:", self.pid)
        print("Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total:", self.calculate_total())

p1 = Product(101, "Pen", 10, 5)
p1.display()
