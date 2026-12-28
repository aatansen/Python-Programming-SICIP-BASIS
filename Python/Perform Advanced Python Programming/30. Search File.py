# 3.5 Searching and changing file content
import os

file_name = "search_demo.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write("Python is easy to learn.\nPython is powerful.\n")

with open(file_name, "r", encoding="utf-8") as file:
    lines = file.readlines()

for line in lines:
    if "Python" in line:
        print("Found:", line.strip())

with open(file_name, "w", encoding="utf-8") as file:
    for line in lines:
        file.write(line.replace("powerful", "popular"))

with open(file_name, "r", encoding="utf-8") as file:
    print(file.read())

os.remove(file_name)
