# 4.7 Multiple inheritance
class Father:
    def skills(self):
        print("Gardening")


class Mother:
    def skills(self):
        print("Cooking")


class Child(Father, Mother):
    pass


child = Child()
child.skills()
