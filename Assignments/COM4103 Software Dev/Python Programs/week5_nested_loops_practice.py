# COM4103 Week 5 portfolio deliverable.

import calendar
import random
from datetime import datetime


def passwordProtection():
    # Allow three password attempts before locking the user out.
    correctPassword = "password123"
    attempts = 3

    for attempt in range(attempts):
        passwordInput = input("Enter your password: ").strip()
        if passwordInput == correctPassword:
            print("You have successfully logged on.")
            break

        attempts -= 1
        if attempts == 0:
            print("Locked out. Please contact the system administrator.")
        else:
            print(f"Incorrect password. You have {attempts} attempt(s) left.")


def nestedShapes():
    # Use nested loops to draw boxes and letter shapes.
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


def numberGrid():
    # Print a continuous two-digit number grid.
    number = 1
    for row in range(5):
        for column in range(7):
            print(f"{number:02}", end=" " if column < 6 else "")
            number += 1
        print()


def practiceTasks():
    # Run age, guessing, times-table, and menu practice tasks.
    fileCount = 0
    fileCount += 1
    fileSize = 1000
    print(f"The number of files is {fileCount}, the file size is [{fileSize}].")

    while True:
        try:
            age = int(input("Enter your age: ").strip())
            if age >= 0:
                break
            print("Age cannot be negative.")
        except ValueError:
            print("Please enter a whole-number age.")

    if age < 18:
        print("You are a child.")
    elif age < 66:
        print("You are an adult.")
    else:
        print("You are a pensioner.")

    randomNumber = random.randint(1, 100)
    while True:
        try:
            guess = int(input("Guess a number from 1 to 100: ").strip())
            if not 1 <= guess <= 100:
                print("The guess must be between 1 and 100.")
            elif guess < randomNumber:
                print("The correct number is higher.")
            elif guess > randomNumber:
                print("The correct number is lower.")
            else:
                print("Correct: you guessed the number!")
                break
        except ValueError:
            print("Please enter a whole number.")

    print("\n12 times table:")
    for multiplier in range(1, 13):
        print(f"12 x {multiplier} = {12 * multiplier}")

    print("\nAll times tables:")
    for table in range(1, 13):
        for multiplier in range(1, 13):
            print(f"{table:2} x {multiplier:2} = {table * multiplier:3}")


def standardCalendar():
    # Validate a year and display each month as a calendar grid.
    while True:
        try:
            year = int(input("Enter a year: ").strip())
            if 1 <= year <= 9999:
                break
            print("Please enter a year from 1 to 9999.")
        except ValueError:
            print("Please enter a valid year.")

    for month in range(1, 13):
        print(f"\n{datetime(year, month, 1).strftime('%B')}")
        print("Mon Tue Wed Thu Fri Sat Sun")
        weekday = datetime(year, month, 1).weekday()

        for index in range(weekday):
            print(" -- ", end="")

        for day in range(1, calendar.monthrange(year, month)[1] + 1):
            print(f" {day:02} ", end="")
            weekday = (weekday + 1) % 7
            if weekday == 0:
                print()
        print()


def functionsLab():
    # Demonstrate the separate Week 5 Functions worksheet.
    def welcome():
        print("Welcome to Python Functions")

    def greet(name="Guest"):
        print("Hello", name)

    def add(a, b):
        return a + b

    def rectangle_area(length, width):
        return length * width

    def calculate_average(*marks):
        if not marks:
            return 0
        return sum(marks) / len(marks)

    def largest_number(*values):
        return max(values) if values else None

    def convert_to_seconds(minutes):
        return minutes * 60

    def convert_celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32

    def count_vowels(word):
        return sum(1 for character in word.lower() if character in "aeiou")

    def even_or_odd(number):
        return "EVEN" if number % 2 == 0 else "ODD"

    def introduce(name, age):
        print(name, age)

    def student_details(name, course, level):
        print("Name:", name)
        print("Course:", course)
        print("Level:", level)

    welcome()
    greet()
    greet("Sarah")
    introduce(age=20, name="John")
    student_details(level=4, course="Software Development", name="Alex")
    print("Add:", add(10, 5))
    print("Rectangle area:", rectangle_area(4, 3))
    print("Average:", calculate_average(65, 72, 81))
    print("Highest number:", largest_number(12, 75, 31))
    print("Minutes in seconds:", convert_to_seconds(5))
    print("Celsius to Fahrenheit:", convert_celsius_to_fahrenheit(20))
    print("Vowels:", count_vowels("Functions"))
    print("Number result:", even_or_odd(12))

    studentName = input("Enter the student name: ").strip()
    assessmentMarks = []
    while len(assessmentMarks) < 3:
        try:
            mark = int(
                input(f"Enter assessment mark {len(assessmentMarks) + 1}: ").strip()
            )
            if 0 <= mark <= 100:
                assessmentMarks.append(mark)
            else:
                print("Mark must be from 0 to 100.")
        except ValueError:
            print("Please enter a whole number.")

    averageMark = calculate_average(*assessmentMarks)
    result = "PASS" if averageMark >= 40 else "FAIL"
    print("Student Report")
    print("-------------------------")
    print("Name:", studentName)
    print("Average Mark:", f"{averageMark:.1f}")
    print("Result:", result)


def main():
    while True:
        print("\nCOM4103 Week 5 Lab")
        print("1. Password protection")
        print("2. Nested-loop shapes")
        print("3. Number grid")
        print("4. Practice tasks")
        print("5. Standard calendar")
        print("6. Functions lab")
        print("0. Exit")

        choice = input("Choose 0-6: ").strip()
        match choice:
            case "1":
                passwordProtection()
            case "2":
                nestedShapes()
            case "3":
                numberGrid()
            case "4":
                practiceTasks()
            case "5":
                standardCalendar()
            case "6":
                functionsLab()
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()
