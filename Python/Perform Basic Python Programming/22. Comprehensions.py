# 7.3 List, set, and dictionary comprehensions
numbers = [1, 2, 3, 4]

squares = [number * number for number in numbers]
print(squares)

unique_squares = {number * number for number in numbers}
print(unique_squares)

square_dict = {number: number * number for number in numbers}
print(square_dict)
