# 1.6 Choosing a data structure
# A list keeps order, but a membership check scans the list.
# A set stores unique values and gives fast membership checks.
numbers_list = [1, 2, 3, 4, 5]
numbers_set = {1, 2, 3, 4, 5}

print("List contains 3:", 3 in numbers_list)
print("Set contains 3:", 3 in numbers_set)
