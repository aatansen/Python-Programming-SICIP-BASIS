# 1.2 Binary search (the list must be sorted)
def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1

    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == target:
            return middle
        elif numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


numbers = [1, 2, 5, 7, 9]
print(binary_search(numbers, 7))
print(binary_search(numbers, 4))
