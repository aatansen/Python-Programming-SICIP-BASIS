# 1.3 Linked list data structure
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first = Node("A")
second = Node("B")
third = Node("C")

first.next = second
second.next = third

current = first
while current is not None:
    print(current.data)
    current = current.next
