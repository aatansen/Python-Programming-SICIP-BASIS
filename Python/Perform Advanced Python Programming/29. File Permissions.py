# 3.4 File permissions
import os
import stat

file_name = "permission_demo.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Permission test")

# Make the file read-only.
os.chmod(file_name, stat.S_IREAD)
mode = os.stat(file_name).st_mode
print("Read-only:", not bool(mode & stat.S_IWRITE))

# Restore write permission.
os.chmod(file_name, stat.S_IWRITE)
mode = os.stat(file_name).st_mode
print("Writable:", bool(mode & stat.S_IWRITE))

os.remove(file_name)
