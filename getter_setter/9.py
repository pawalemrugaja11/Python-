class Car:
    def __init__(self):
        self.__speed = 0

    def set_speed(self, speed):
        self.__speed = speed

    def get_speed(self):
        return self.__speed


c = Car()
c.set_speed(80)
print("Speed:", c.get_speed())
