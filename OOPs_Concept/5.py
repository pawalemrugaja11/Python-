class Father:
    def show(self):
        print("Father's property")

class Son(Father):
    def show(self):
        print("Son's property")

s = Son()
s.show()
