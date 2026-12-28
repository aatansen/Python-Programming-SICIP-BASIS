# 1.3 Stack data structure (LIFO: last in, first out)
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


stack = Stack()
stack.push("A")
stack.push("B")
stack.push("C")

print("Stack:", stack.items)
print("Top item:", stack.peek())
print("Removed:", stack.pop())
print("Stack after pop:", stack.items)
print("Is empty:", stack.is_empty())
