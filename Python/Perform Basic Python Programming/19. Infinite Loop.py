# 6.7 Infinite loop with safe termination
count = 0

while True:
    count += 1
    print("Run number:", count)

    if count == 3:
        break

print("Loop stopped safely.")
