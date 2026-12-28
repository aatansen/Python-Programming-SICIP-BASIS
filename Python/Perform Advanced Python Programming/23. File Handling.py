# 3.1 File creation, writing, reading, and closing
import os

file_name = "sample.txt"

# The with statement closes the file automatically.
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Hello, file!\n")
    file.write("Python file handling.\n")

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

print(content)
os.remove(file_name)
