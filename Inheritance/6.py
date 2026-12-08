class Vehicle:
    def display(self):
        print("This is a vehicle")

class Car(Vehicle):
    def car_info(self):
        print("Car: Swift")

class Bike(Vehicle):
    def bike_info(self):
        print("Bike: Honda")

c = Car()
c.display()
c.car_info()

b = Bike()
b.display()
b.bike_info()
