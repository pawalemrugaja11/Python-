class Mobile:
    def __init__(self):
        self.__number = 0

    def set_number(self, number):
        self.__number = number

    def get_number(self):
        return self.__number


m = Mobile()
m.set_number(9876543210)
print("Mobile Number:", m.get_number())
