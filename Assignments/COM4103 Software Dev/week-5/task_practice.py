# Week 5 practice: variable arithmetic, age groups, guessing, times tables, and menu validation.

import random

print("Practice 1")
file_count = 0
file_size = None
file_count += 1
file_size = 1000
print(f"The number of files is {file_count}, the file size is [{file_size}].")

print("\nPractice 2")
while True:
    try:
        age = int(input("Enter your age: ").strip())
        if age < 0:
            print("Age cannot be negative.")
            continue
        break
    except ValueError:
        print("Please enter a whole-number age.")

if age < 18:
    age_group = "child"
elif age < 66:
    age_group = "adult"
else:
    age_group = "pensioner"
print(f"You are a {age_group}.")

print("\nPractice 3")
random_number = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess a number from 1 to 100: ").strip())
        if not 1 <= guess <= 100:
            print("The guess must be between 1 and 100.")
        elif guess < random_number:
            print("The correct number is higher.")
        elif guess > random_number:
            print("The correct number is lower.")
        else:
            print("Correct: you guessed the number!")
            break
    except ValueError:
        print("Please enter a whole number.")

print("\nPractice 4")
for table in range(1, 13):
    for multiplier in range(1, 13):
        print(f"{table:2} x {multiplier:2} = {table * multiplier:3}")

print("\nPractice 5")
print("1. View profile")
print("2. Edit profile")
print("3. View settings")
print("4. Change settings")
print("5. Exit")

while True:
    try:
        choice = int(input("Choose 1-5: ").strip())
        if 1 <= choice <= 5:
            break
        print("Error: the choice must be between 1 and 5.")
    except ValueError:
        print("Error: please enter a number.")

print(f"You selected menu option {choice}.")
