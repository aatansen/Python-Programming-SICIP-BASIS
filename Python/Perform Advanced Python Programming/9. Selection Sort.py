# 1.2 Selection sort
def selection_sort(numbers):
    numbers = numbers.copy()
    for i in range(len(numbers)):
        smallest = i
        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[smallest]:
                smallest = j
        numbers[i], numbers[smallest] = numbers[smallest], numbers[i]
    return numbers


print(selection_sort([5, 2, 9, 1]))
