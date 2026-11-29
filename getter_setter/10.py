class Laptop:
    def __init__(self):
        self.__brand = ""
        self.__ram = 0

    def set_brand(self, brand):
        self.__brand = brand

    def get_brand(self):
        return self.__brand

    def set_ram(self, ram):
        self.__ram = ram

    def get_ram(self):
        return self.__ram


l = Laptop()
l.set_brand("HP")
l.set_ram(8)

print("Brand:", l.get_brand())
print("RAM:", l.get_ram(), "GB")
