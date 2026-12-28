# 7.9 Dictionary operations
student = {"name": "Md. Alahi Almin", "age": 20}

print(student["name"])
print(student.get("grade", "Not assigned"))

student["grade"] = "A"
student["age"] = 21
print(student)

print(student.keys())
print(student.values())
print(student.items())
