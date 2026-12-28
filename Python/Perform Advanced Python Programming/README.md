# Perform Advanced Python Programming

This folder contains small, standalone Python examples for the advanced Python
programming unit. Each numbered `.py` file focuses on one concept.

## 1. Implement Common Data Structures and Algorithms

### 1.1 Common Data Structures

Common Python data structures include:

- **List** — ordered, changeable, allows duplicate values
- **Tuple** — ordered, unchangeable, allows duplicate values
- **Set** — unordered, unique values, fast membership checks
- **Dictionary** — key-value pairs with fast lookup by key
- **Stack** — last in, first out (LIFO)
- **Queue** — first in, first out (FIFO)
- **Linked list** — nodes connected by references
- **Tree** — hierarchical nodes with parent/child relationships
- **Graph** — nodes connected by edges
- **Hash table** — key-value storage using hashing

### 1.2 Searching and Sorting Algorithms

- **Linear search** checks each item one by one. Time complexity: `O(n)`.
- **Binary search** repeatedly halves a sorted list. Time complexity: `O(log n)`.
- **Bubble sort** swaps adjacent items until sorted. Time complexity: `O(n²)`.
- **Selection sort** selects the smallest remaining item each round. Time complexity: `O(n²)`.
- **Insertion sort** inserts each item into its correct position. Time complexity: `O(n²)`.
- **Merge sort** divides the list and merges sorted halves. Time complexity: `O(n log n)`.
- **Quick sort** partitions around a pivot. Average time complexity: `O(n log n)`.

### 1.3 Data Structures Implemented in Python

See files 1–5 for stack, queue, linked list, binary tree, and graph examples.

### 1.4 Testing and Verifying Algorithms

Algorithms can be checked with sample inputs, edge cases, and `assert` statements.
File 13 runs assertions against search and sorting functions.

### 1.5 Time and Space Complexity

Big O notation describes how running time or memory grows with input size.

| Complexity | Meaning |
| --- | --- |
| `O(1)` | Constant time |
| `O(log n)` | Logarithmic time |
| `O(n)` | Linear time |
| `O(n log n)` | Linearithmic time |
| `O(n²)` | Quadratic time |

**Time complexity** measures how long an algorithm takes. **Space complexity**
measures how much extra memory it needs. File 14 compares list and set lookup
time using `timeit`.

### 1.6 Choosing the Right Data Structure

Choose based on the operations the program performs most often:

- Need order and indexing: use a **list** or **tuple**.
- Need fast membership checks: use a **set**.
- Need fast lookup by key: use a **dictionary**.
- Need LIFO behavior: use a **stack**.
- Need FIFO behavior: use a **queue**.
- Need hierarchical data: use a **tree**.
- Need relationships between items: use a **graph**.

File 15 shows a simple list-versus-set membership example.

## 2. Use Python Modules and Packages

### 2.1 Modules and Packages

- A **module** is a `.py` file containing Python code.
- A **package** is a folder containing modules and an `__init__.py` file.
- Modules are imported with `import module_name` or `from module_name import name`.

### 2.2 Built-in Modules

Python includes many built-in modules. Files 16–18 demonstrate `math`, `random`,
and `datetime`.

### 2.3 Networking Modules

The `socket` module is used for low-level network communication. File 19 creates
a socket and displays local host information.

### 2.4 Tkinter for GUI Applications

`tkinter` is Python's standard GUI toolkit. File 20 creates a small window with a
label and a button.

### 2.5 External Packages

External packages are installed from PyPI using `pip`:

```bash
python -m pip install requests
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

Use a virtual environment to keep project packages separate:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2.6 Custom Modules and Packages

Files 21 and 22 use the support files in the `custom_modules/` folder:

```text
custom_modules/
├── __init__.py
├── my_module.py
└── my_package/
    ├── __init__.py
    └── math_tools.py
```

- [my_module.py](custom_modules/my_module.py) is a custom module.
- [my_package/](custom_modules/my_package/) is a custom package.
- `custom_modules/__init__.py` makes `custom_modules` importable as a package.
- File 21 imports both the module and the package.
- File 22 reads the module's documentation and version number.

### 2.7 Module Documentation and Versioning

- Add a module docstring at the top of each file.
- Add docstrings to functions and classes.
- Store a version string such as `__version__ = "1.0.0"`.
- Use semantic versioning: `MAJOR.MINOR.PATCH`.
- Keep a changelog or README when a module changes.

The custom module in `custom_modules/my_module.py` includes both a module
docstring and a `__version__` value, which file 22 displays.

## 3. Perform File Handling

### 3.1 File Operations

Common file modes:

- `"r"` — read
- `"w"` — write and overwrite
- `"a"` — append
- `"x"` — create a new file
- `"b"` — binary mode

The `with open(...)` statement closes the file automatically. File 23 writes,
reads, and closes a file.

### 3.2 File Paths and Directories

- `sys` provides information about the Python runtime and `sys.path`.
- `os` creates, removes, and inspects files and directories.
- `os.path` joins and inspects paths.
- `shutil` copies, moves, and removes files and folders.

Files 24–26 demonstrate `sys`, `os`, and `shutil`.

### 3.3 File Compression and Encoding

- `zipfile` creates and reads ZIP archives.
- `gzip` handles GZIP files.
- `encoding="utf-8"` reads and writes Unicode text safely.

Files 27 and 28 demonstrate compression and UTF-8 encoding.

### 3.4 File Permissions and Encoding

- `os.chmod()` changes file permissions.
- `os.stat()` reads file metadata.
- The `stat` module provides permission constants.
- Always specify an encoding when working with text files.

File 29 demonstrates permissions, and file 28 demonstrates UTF-8 encoding.

### 3.5 Searching and Manipulating File Content

Read file lines with `read()`, `readline()`, or `readlines()`. Search with `in`,
and modify text with `replace()`, `split()`, or `join()`. File 30 searches and
rewrites file content.

## 4. Implement Object-Oriented Programming

### 4.1 Basic Concepts of OOP

- **Class** — a blueprint for creating objects
- **Object** — an instance of a class
- **Attribute** — data stored on an object
- **Method** — a function defined inside a class
- **Constructor** — `__init__`, which initializes a new object
- **Encapsulation** — keeping data and methods together and controlling access
- **Inheritance** — creating a new class from an existing class
- **Polymorphism** — using the same interface for different types
- **Abstraction** — hiding implementation details behind a simpler interface

### 4.2 Classes, Objects, Methods, Attributes, and Constructors

Files 31 and 32 demonstrate a class, an object, attributes, methods, and the
`__init__` constructor.

### 4.3 Inheritance, Overriding, and `super()`

Files 33 and 34 show inheritance, method overriding, and calling a parent method
with `super()`.

### 4.4 Encapsulation and Polymorphism

File 35 demonstrates encapsulation with a private-style attribute. File 36
demonstrates polymorphism with different classes using the same method name.

### 4.5 Abstraction

File 37 uses `ABC` and `@abstractmethod` to define a general interface that
subclasses must implement.

### 4.6 Abstract Base Classes and Interface Classes

Files 38 and 39 show an abstract base class and an interface-like class using
Python's `abc` module.

### 4.7 Method Resolution Order and Multiple Inheritance

File 40 demonstrates multiple inheritance. File 41 prints `__mro__`, which shows
the order Python uses to find methods in a class hierarchy.

## 5. Handle Python Exceptions

### 5.1 Error Handling and Exceptions

Errors can stop a program. Exception handling lets a program respond to problems
and continue running safely.

### 5.2 `try-except`

File 42 uses `try-except` to catch a `ValueError`.

### 5.3 Multiple Exceptions

File 43 catches more than one exception type in a single block.

### 5.4 `else` and `finally`

File 44 demonstrates `else` (runs when no exception occurs) and `finally` (always
runs).

### 5.5 Built-in Exceptions

Common built-in exceptions include:

- `ValueError`
- `TypeError`
- `IndexError`
- `KeyError`
- `ZeroDivisionError`
- `FileNotFoundError`
- `AttributeError`
- `ImportError`
- `StopIteration`

File 45 demonstrates several built-in exception names.

### 5.6 Custom Exceptions

File 46 defines a custom exception by inheriting from `Exception`.

### 5.7 Exception Chaining and Nested Exceptions

- `raise NewError(...) from original_error` chains exceptions.
- Nested `try` blocks handle errors at different levels.

Files 47 and 48 demonstrate exception chaining and nested exceptions.

## Practice Files

### Data Structures and Algorithms

1. [Stack](1.%20Stack.py)
2. [Queue](2.%20Queue.py)
3. [Linked List](3.%20Linked%20List.py)
4. [Binary Tree](4.%20Binary%20Tree.py)
5. [Graph](5.%20Graph.py)
6. [Linear Search](6.%20Linear%20Search.py)
7. [Binary Search](7.%20Binary%20Search.py)
8. [Bubble Sort](8.%20Bubble%20Sort.py)
9. [Selection Sort](9.%20Selection%20Sort.py)
10. [Insertion Sort](10.%20Insertion%20Sort.py)
11. [Merge Sort](11.%20Merge%20Sort.py)
12. [Quick Sort](12.%20Quick%20Sort.py)
13. [Algorithm Test](13.%20Algorithm%20Test.py)
14. [Time Complexity](14.%20Time%20Complexity.py)
15. [Choose Data Structure](15.%20Choose%20Data%20Structure.py)

### Modules and Packages

16. [Math Module](16.%20Math%20Module.py)
17. [Random Module](17.%20Random%20Module.py)
18. [Datetime Module](18.%20Datetime%20Module.py)
19. [Socket Module](19.%20Socket%20Module.py)
20. [Tkinter GUI](20.%20Tkinter%20GUI.py)
21. [Custom Module](21.%20Custom%20Module.py)
22. [Module Info](22.%20Module%20Info.py)

### File Handling

23. [File Handling](23.%20File%20Handling.py)
24. [Sys Module](24.%20Sys%20Module.py)
25. [OS Module](25.%20OS%20Module.py)
26. [Shutil Module](26.%20Shutil%20Module.py)
27. [Zip File](27.%20Zip%20File.py)
28. [Encoding](28.%20Encoding.py)
29. [File Permissions](29.%20File%20Permissions.py)
30. [Search File](30.%20Search%20File.py)

### Object-Oriented Programming

31. [Class and Object](31.%20Class%20and%20Object.py)
32. [Constructor](32.%20Constructor.py)
33. [Inheritance](33.%20Inheritance.py)
34. [Super Function](34.%20Super%20Function.py)
35. [Encapsulation](35.%20Encapsulation.py)
36. [Polymorphism](36.%20Polymorphism.py)
37. [Abstraction](37.%20Abstraction.py)
38. [Abstract Base Class](38.%20Abstract%20Base%20Class.py)
39. [Interface Class](39.%20Interface%20Class.py)
40. [Multiple Inheritance](40.%20Multiple%20Inheritance.py)
41. [Method Resolution Order](41.%20Method%20Resolution%20Order.py)

### Exceptions

42. [Try Except](42.%20Try%20Except.py)
43. [Multiple Exceptions](43.%20Multiple%20Exceptions.py)
44. [Else Finally](44.%20Else%20Finally.py)
45. [Built-in Exceptions](45.%20Built-in%20Exceptions.py)
46. [Custom Exception](46.%20Custom%20Exception.py)
47. [Exception Chaining](47.%20Exception%20Chaining.py)
48. [Nested Exception](48.%20Nested%20Exception.py)

## Running a File

From this directory, run any file with:

```bash
python "1. Stack.py"
```
