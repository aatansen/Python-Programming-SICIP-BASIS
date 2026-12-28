# 1.2 Insertion sort
def insertion_sort(numbers):
    numbers = numbers.copy()
    for i in range(1, len(numbers)):
        current = numbers[i]
        j = i - 1
        while j >= 0 and numbers[j] > current:
            numbers[j + 1] = numbers[j]
            j -= 1
        numbers[j + 1] = current
    return numbers


print(insertion_sort([5, 2, 9, 1]))
