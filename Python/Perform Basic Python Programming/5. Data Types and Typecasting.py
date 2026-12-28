# 4.5 Data types and typecasting
name = "Md. Alahi Almin"        # string
age = 20              # integer
height = 1.65         # float
is_student = True     # boolean

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

# Typecasting changes one type into another.
age_text = "20"
age_number = int(age_text)
print(age_number + 5)
print(str(age_number) + " years old")
