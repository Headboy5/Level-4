# Week 3, Task 4: validated calculator with repeat and operator validation.

while True:
    operator = input("Which operation do you want (+, -, *, /): ").strip()
    if operator in ("+", "-", "*", "/"):
        break
    print("Sorry, choose +, -, *, or /. ")

while True:
    try:
        number1 = float(input("Enter first number: ").strip())
        number2 = float(input("Enter second number: ").strip())

        if operator == "+":
            result = number1 + number2
        elif operator == "-":
            result = number1 - number2
        elif operator == "*":
            result = number1 * number2
        else:
            if number2 == 0:
                print("Error: You cannot divide by zero.")
                continue
            result = number1 / number2

        print(f"{number1:g} {operator} {number2:g} = {result:g}")
    except ValueError:
        print("Error: Please enter valid numbers.")

    while True:
        answer = input("Do you want another go (y/n): ").strip().lower()
        if answer in ("y", "n"):
            break
        print("Sorry, you must answer 'y' or 'n'.")

    if answer == "n":
        break
