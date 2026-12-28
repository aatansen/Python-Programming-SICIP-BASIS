# 5.4 else and finally
try:
    number = int("10")
except ValueError:
    print("Invalid number.")
else:
    print("Conversion succeeded:", number)
finally:
    print("This always runs.")
