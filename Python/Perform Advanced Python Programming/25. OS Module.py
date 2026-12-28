# 3.2 Working with files and folders using os
import os

folder = "demo_folder"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "note.txt")
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello from the os module.")

print("Folder exists:", os.path.exists(folder))
print("File exists:", os.path.exists(file_path))
print("File name:", os.path.basename(file_path))

os.remove(file_path)
os.rmdir(folder)
print("Demo folder removed.")
