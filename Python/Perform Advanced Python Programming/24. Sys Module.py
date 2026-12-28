# 3.2 Using the sys module
import sys

print("Python version:", sys.version.split()[0])
print("Script name:", sys.argv[0])
print("Path entries:", len(sys.path))
