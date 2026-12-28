# 4.6 Interface-like class using ABC
from abc import ABC, abstractmethod


class Printable(ABC):
    @abstractmethod
    def print_details(self):
        pass


class Book(Printable):
    def __init__(self, title):
        self.title = title

    def print_details(self):
        print("Book:", self.title)


book = Book("Python Basics")
book.print_details()
