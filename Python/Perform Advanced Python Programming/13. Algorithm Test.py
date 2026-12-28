# 1.4 Testing algorithms for correctness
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


def bubble_sort(numbers):
    numbers = numbers.copy()
    for i in range(len(numbers)):
        for j in range(0, len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers


assert binary_search([1, 2, 3, 4, 5], 4) == 3
assert binary_search([1, 2, 3, 4, 5], 6) == -1
assert bubble_sort([3, 1, 2]) == [1, 2, 3]

print("All tests passed.")
