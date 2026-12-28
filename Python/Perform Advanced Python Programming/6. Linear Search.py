# 1.2 Linear search
def linear_search(numbers, target):
    for index, number in enumerate(numbers):
        if number == target:
            return index
    return -1


numbers = [5, 2, 9, 1, 7]
print(linear_search(numbers, 9))
print(linear_search(numbers, 4))
