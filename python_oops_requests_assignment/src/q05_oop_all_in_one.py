class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        return "Driving..."

class Car(Vehicle):
    def drive(self):
        return f"{self.brand} car is driving!"

class ElectricCar(Car):
    def drive(self):
        return f"{self.brand} electric car is driving silently!"


if __name__ == "__main__":
    v = Vehicle("Generic")
    c = Car("Toyota")
    e = ElectricCar("Tesla")

    print(v.drive())
    print(c.drive())
    print(e.drive())
