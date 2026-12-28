# 8.4 Keyword arguments
def student_info(**details):
    for key, value in details.items():
        print(key, ":", value)

student_info(name="Md. Alahi Almin", age=20, course="Python")
