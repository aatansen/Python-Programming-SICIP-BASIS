# 4.8 Error handling
try:
    number = 10 / 0
except ZeroDivisionError:
    print("You cannot divide by zero.")

try:
    age = int("twenty")
except ValueError:
    print("Please enter a valid number.")
