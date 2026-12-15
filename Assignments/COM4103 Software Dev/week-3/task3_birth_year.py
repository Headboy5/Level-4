# Week 3, Task 3: validate a birth year and calculate approximate age.

CURRENT_YEAR = 2026

while True:
    try:
        year = int(input("What year were you born? ").strip())
        if 1900 <= year <= 2011:
            break
        print("Sorry, please enter a valid year.")
    except ValueError:
        print("Sorry, please enter a valid year.")

age = CURRENT_YEAR - year
print(f"You are about {age} years old.")
