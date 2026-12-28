# 1.2 Bubble sort
def bubble_sort(numbers):
    numbers = numbers.copy()
    for i in range(len(numbers)):
        for j in range(0, len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers


print(bubble_sort([5, 2, 9, 1]))
