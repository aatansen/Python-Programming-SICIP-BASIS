# 1.5 Measuring time complexity with timeit
import timeit

list_time = timeit.timeit(
    "1000000 in numbers",
    setup="numbers = list(range(1000000))",
    number=10,
)

set_time = timeit.timeit(
    "1000000 in numbers",
    setup="numbers = set(range(1000000))",
    number=10,
)

print("List lookup time:", list_time)
print("Set lookup time:", set_time)
