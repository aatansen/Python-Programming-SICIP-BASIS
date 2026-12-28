# 3.3 and 3.4 Text encoding
import os

text = "Hello, world! Café"
file_name = "encoded.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write(text)

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

print("Read with UTF-8:", content)
os.remove(file_name)
