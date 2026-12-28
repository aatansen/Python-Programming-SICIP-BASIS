# 7.4 Frozenset
# A frozenset is an immutable set.
# It cannot be changed after it is created.
frozen = frozenset([1, 2, 3])

print(frozen)
print(2 in frozen)

# This would give an error:
# frozen.add(4)
