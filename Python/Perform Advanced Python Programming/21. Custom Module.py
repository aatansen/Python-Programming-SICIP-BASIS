# 2.6 Custom module and package
from custom_modules import my_module
from custom_modules.my_package import math_tools

print(my_module.greet("Amina"))
print("Sum:", math_tools.add(2, 3))
