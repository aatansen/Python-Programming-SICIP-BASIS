# 1.2 Quick sort
def quick_sort(numbers):
    if len(numbers) <= 1:
        return numbers

    pivot = numbers[0]
    smaller = []
    equal = []
    larger = []

    for number in numbers:
        if number < pivot:
            smaller.append(number)
        elif number > pivot:
            larger.append(number)
        else:
            equal.append(number)

    return quick_sort(smaller) + equal + quick_sort(larger)


print(quick_sort([5, 2, 9, 1]))
