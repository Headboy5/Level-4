# Week 5: nested loops and a continuous 7 x 5 two-digit number grid.

number = 1

for row in range(5):
    for column in range(7):
        print(f"{number:02}", end=" " if column < 6 else "")
        number += 1
    print()
