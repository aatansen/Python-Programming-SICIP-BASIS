# 1.3 Queue data structure (FIFO: first in, first out)
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0


queue = Queue()
queue.enqueue("A")
queue.enqueue("B")
queue.enqueue("C")

print("Queue:", queue.items)
print("Removed:", queue.dequeue())
print("Queue after dequeue:", queue.items)
print("Is empty:", queue.is_empty())
