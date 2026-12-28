# 4.2 Constructor (__init__)
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def info(self):
        print("Brand:", self.brand)
        print("Color:", self.color)


car = Car("Toyota", "Red")
car.info()
