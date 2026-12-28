# 6.5 Nested loops and conditions
for row in range(1, 4):
    for column in range(1, 4):
        if row == column:
            print("Match:", row, column)
