# Week 3, Stage 1: for loops and comma-separated output.


for number in range(1, 11):
    print(number, end=", " if number < 10 else "\n")

print()

for number in range(9, 50, 2):
    print(number, end=", " if number < 49 else "\n")

print()

for number in range(100, 51, -2):
    print(number, end=", " if number > 52 else "\n")
