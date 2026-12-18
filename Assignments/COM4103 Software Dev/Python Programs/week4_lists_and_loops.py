from math import ceil, sqrt

# Store the seven weekday names used by the exercises.
weekdays = [
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
]


# Exercise: Display each weekday using individual print statements.
def displayWeekdaysIndividually() -> None:
    print(weekdays[0])
    print(weekdays[1])
    print(weekdays[2])
    print(weekdays[3])
    print(weekdays[4])
    print(weekdays[5])
    print(weekdays[6])


# Exercise: Display all weekdays using a for loop.
def displayWeekdaysWithLoop() -> None:
    for day in weekdays:
        print(day)


# Exercise: Display the first letter of a name.
def displayFirstNameLetter(firstName: str) -> None:
    if not firstName:
        print("Name cannot be empty")
        return
    print(firstName[0])


# Exercise: Display weekdays beginning with S or T.
def displaySelectedWeekdays() -> None:
    for dayString in weekdays:
        if dayString[0] in ("S", "T"):
            print(dayString)


# Exercise: Display the first letter of every weekday in uppercase.
def displayWeekdayInitials() -> None:
    for index in range(len(weekdays)):
        print(weekdays[index][0].upper())


# Exercise: Calculate the sum of all values in the worksheet's numbers list.
# Add every number in the worksheet list.
def sumListElements() -> int:
    numbers = [1, 3, 4, 6, 7, 8, 19, 2, 4, 6, 7, 8, 13, 17, 11]
    sum = 0
    for number in numbers:
        sum += number

    print("The sum of your array elements is:", sum)
    return sum


# Exercise: Read a list from the user and display it in reverse and sorted order.
# Read a list, validate it, then show it backwards and sorted.
def listFromUserInput() -> None:
    while True:
        try:
            listSize = int(input("How many numbers are in the list? ").strip())
            if listSize > 0:
                break
            print("List size must be greater than zero.")
        except ValueError:
            print("Please enter a whole number.")

    userList = [0] * listSize

    for index in range(listSize):
        while True:
            try:
                userList[index] = int(input(f"Enter number {index + 1}: ").strip())
                break
            except ValueError:
                print("Please enter a whole number.")

    print("List in reverse order:")
    for index in range(listSize - 1, -1, -1):
        print(userList[index])

    userList.sort()
    print("Sorted list:", userList)


# Count positive, negative, and zero values, then display ratios.
def plusMinus(arr: list[int]) -> None:
    if not arr:
        raise ValueError("arr must contain at least one integer")

    positiveCount = sum(1 for number in arr if number > 0)
    negativeCount = sum(1 for number in arr if number < 0)
    zeroCount = len(arr) - positiveCount - negativeCount

    print(f"{positiveCount / len(arr):.6f}")
    print(f"{negativeCount / len(arr):.6f}")
    print(f"{zeroCount / len(arr):.6f}")


# Draw a simple text circle from the chosen radius.
def drawCircle(radius: int) -> None:
    if radius < 1:
        raise ValueError("radius must be at least 1")

    for verticalOffset in range(-radius, radius + 1):
        numberOfX = max(1, ceil(2 * sqrt(radius**2 - verticalOffset**2)))
        padding = max(0, radius - numberOfX // 2)
        print(" " * padding + "X" * numberOfX)


# Display the exercise menu and run the selected task.
def main() -> None:
    while True:
        print("\nCOM4103 Week 4 Exercises")
        print("1. Display weekdays individually")
        print("2. Display weekdays with a loop")
        print("3. Display the first letter of a name")
        print("4. Display weekdays beginning with S or T")
        print("5. Display weekday initials")
        print("6. Sum the worksheet list")
        print("7. Read and reverse a list")
        print("8. Plus Minus")
        print("9. Draw a circle")
        print("0. Exit")

        choice = input("Choose an exercise: ").strip()
        match choice:
            case "1":
                displayWeekdaysIndividually()
            case "2":
                displayWeekdaysWithLoop()
            case "3":
                firstName = input("Enter your first name: ").strip()
                displayFirstNameLetter(firstName)
            case "4":
                displaySelectedWeekdays()
            case "5":
                displayWeekdayInitials()
            case "6":
                sumListElements()
            case "7":
                listFromUserInput()
            case "8":
                plusMinus([1, 1, 0, -1, -1])
            case "9":
                while True:
                    try:
                        radius = int(input("Enter the circle radius: ").strip())
                        if radius >= 1:
                            break
                        print("Radius must be at least 1.")
                    except ValueError:
                        print("Please enter a whole number.")
                drawCircle(radius)
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice. Select a number from 0 to 9.")


if __name__ == "__main__":
    main()
