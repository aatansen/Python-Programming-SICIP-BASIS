# 6.4 Break, continue, and pass
for number in range(1, 6):
    if number == 3:
        break
    print(number)

for number in range(1, 6):
    if number == 3:
        continue
    print(number)

for number in range(3):
    if number == 1:
        pass
    else:
        print(number)
