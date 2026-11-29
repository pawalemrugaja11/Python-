class Product:
    def __init__(self):
        self.__quantity = 0

    def set_quantity(self, quantity):
        if quantity >= 0:
            self.__quantity = quantity

    def get_quantity(self):
        return self.__quantity


p = Product()
p.set_quantity(20)
print("Quantity:", p.get_quantity())
