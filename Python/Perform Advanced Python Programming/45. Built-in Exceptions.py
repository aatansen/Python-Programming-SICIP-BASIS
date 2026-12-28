# 5.5 Built-in exceptions
print(ZeroDivisionError.__name__)
print(ValueError.__name__)
print(IndexError.__name__)
print(KeyError.__name__)
print(TypeError.__name__)

try:
    result = 10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError caught.")
