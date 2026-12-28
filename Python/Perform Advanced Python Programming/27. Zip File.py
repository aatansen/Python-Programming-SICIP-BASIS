# 3.3 File compression with zipfile
import os
import zipfile

file_name = "zip_data.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write("This file will be compressed.")

with zipfile.ZipFile("archive.zip", "w") as archive:
    archive.write(file_name)

with zipfile.ZipFile("archive.zip", "r") as archive:
    print("Files in archive:", archive.namelist())

os.remove(file_name)
os.remove("archive.zip")
