# 4.3 Inheritance and method overriding
class Animal:
    def speak(self):
        print("Animal makes a sound.")


class Dog(Animal):
    def speak(self):
        print("Dog barks.")


dog = Dog()
dog.speak()
