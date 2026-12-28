# 4.3 Using super() and method overriding
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name, "makes a sound.")


class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog barks.")


dog = Dog("Tommy")
dog.speak()
