# Week 5: nested for loops for boxes and letter shapes.

print("10 x 20 box")
for row in range(10):
    print("X" * 20)

print("\n10 x 5 box")
for row in range(10):
    print("X" * 5)

print("\nL shape")
for row in range(10):
    print("X" * 5)
for row in range(4):
    print("X" * 15)

print("\nT shape")
for row in range(4):
    print("X" * 15)
for row in range(10):
    print("     " + "X" * 5)

print("\nRight triangle")
for row in range(1, 11):
    print("X" * row)

print("\nCentered triangle")
for height in range(1, 9):
    print(" " * (8 - height) + "X" * (2 * height - 1))
