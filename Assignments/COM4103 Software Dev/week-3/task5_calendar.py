# Week 3, Task 5: validate a year, display its calendar, and find a birth weekday.

import calendar
from datetime import datetime


def read_integer(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Sorry, please enter a valid year." if "year" in prompt.lower() else "Sorry, please enter a valid number.")


def read_year():
    while True:
        year = read_integer("Enter a year: ")
        if 1 <= year <= 9999:
            return year
        print("Sorry, please enter a valid year between 1 and 9999.")


year = read_year()

for month in range(1, 13):
    month_name = datetime(year, month, 1).strftime("%B")
    print(month_name)

    for day in range(1, calendar.monthrange(year, month)[1] + 1):
        short_day = datetime(year, month, day).strftime("%a")
        print(f"{short_day} {day}", end="; " if day < calendar.monthrange(year, month)[1] else "\n")
    print()

print("Find the day of the week you were born.")
while True:
    birth_day = read_integer("Enter the day: ")
    birth_month = read_integer("Enter the month: ")
    birth_year = read_integer("Enter the year: ")

    try:
        birth_date = datetime(birth_year, birth_month, birth_day)
        break
    except ValueError:
        print("Sorry, that date does not exist. Please try again.")

print(f"You were born on a {birth_date.strftime('%A')}")
