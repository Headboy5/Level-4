# Week 5 advanced: standard Monday-first calendar display.

import calendar
from datetime import datetime

while True:
    try:
        year = int(input("Enter a year: ").strip())
        if 1 <= year <= 9999:
            break
        print("Please enter a year from 1 to 9999.")
    except ValueError:
        print("Please enter a valid year.")

for month in range(1, 13):
    month_name = datetime(year, month, 1).strftime("%B")
    print(f"\n{month_name}")
    print("Mon Tue Wed Thu Fri Sat Sun")

    first_weekday = datetime(year, month, 1).weekday()
    for index in range(first_weekday):
        print(" -- ", end="")

    weekday = first_weekday
    number_days = calendar.monthrange(year, month)[1]
    for day in range(1, number_days + 1):
        print(f" {day:02} ", end="")
        weekday = (weekday + 1) % 7
        if weekday == 0:
            print()
    print()
