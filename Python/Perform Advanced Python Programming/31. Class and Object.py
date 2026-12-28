# 4.2 Class, object, attribute, and method
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Amina", 20)
student.show()
