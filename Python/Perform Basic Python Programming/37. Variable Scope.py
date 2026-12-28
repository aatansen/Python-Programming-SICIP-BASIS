# 8.7 Variable scope
name = "Md. Alahi Almin"  # global variable

def show_name():
    name = "Rafi"  # local variable
    print("Inside function:", name)

show_name()
print("Outside function:", name)
