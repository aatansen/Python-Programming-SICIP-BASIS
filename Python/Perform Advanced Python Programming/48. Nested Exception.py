# 5.7 Nested exceptions
try:
    try:
        numbers = [1, 2, 3]
        print(numbers[5])
    except IndexError:
        print("Inner exception: index is out of range.")
        raise
except IndexError as error:
    print("Outer exception caught:", error)
