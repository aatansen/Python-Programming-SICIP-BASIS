# 5.3 Multiple exceptions in one block
try:
    numbers = [1, 2, 3]
    print(numbers[5])
except (IndexError, TypeError):
    print("Index or type error occurred.")
