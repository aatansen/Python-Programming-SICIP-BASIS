# 3.2 Copying and moving files using shutil
import os
import shutil

folder = "shutil_demo"
os.makedirs(folder, exist_ok=True)

source_file = os.path.join(folder, "data.txt")
with open(source_file, "w", encoding="utf-8") as file:
    file.write("Important data")

copy_file = os.path.join(folder, "copy.txt")
shutil.copy(source_file, copy_file)
print("Copied file exists:", os.path.exists(copy_file))

moved_file = os.path.join(folder, "moved.txt")
shutil.move(copy_file, moved_file)
print("Folder contents:", os.listdir(folder))

shutil.rmtree(folder)
print("Folder removed:", not os.path.exists(folder))
