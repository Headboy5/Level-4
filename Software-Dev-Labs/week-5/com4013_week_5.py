from calendar import month_name
from datetime import date
from typing import Callable, Iterable


def password_protection(
    password_input: Callable[[str], str],
    correct_password: str = "password123",
    maximum_attempts: int = 3,
) -> bool:
    attempts = maximum_attempts
    for _ in range(maximum_attempts):
        if password_input("Enter your password: ") == correct_password:
            print("You have successfully logged on.")
            return True

        attempts -= 1
        if attempts == 0:
            print("You are locked out. Contact the administrator.")
        else:
            print(f"Incorrect password. You have {attempts} attempts left.")
    return False


def draw_box(height: int, width: int, character: str = "X") -> str:
    if height < 0 or width < 0:
        raise ValueError("height and width must not be negative")
    return "\n".join(character * width for _ in range(height))


def number_grid(rows: int = 5, columns: int = 7) -> str:
    if rows < 0 or columns < 0:
        raise ValueError("rows and columns must not be negative")

    number = 1
    output = []
    for _ in range(rows):
        row = []
        for _ in range(columns):
            row.append(f"{number:02}")
            number += 1
        output.append(" ".join(row))
    return "\n\n".join(output)


def age_category(age: int) -> str:
    if age < 0:
        raise ValueError("age must not be negative")
    if age < 18:
        return "child"
    if age < 65:
        return "adult"
    return "pensioner"


def guessing_game(
    secret: int,
    guesses: Iterable[int],
) -> tuple[bool, list[str]]:
    feedback = []
    for guess in guesses:
        if guess == secret:
            feedback.append("Correct! You guessed the number.")
            return True, feedback
        feedback.append("Higher." if guess < secret else "Lower.")
    return False, feedback


def multiplication_tables(maximum: int = 12) -> str:
    if maximum < 1:
        raise ValueError("maximum must be positive")
    lines = []
    for table in range(1, maximum + 1):
        for multiplier in range(1, maximum + 1):
            lines.append(f"{table} x {multiplier} = {table * multiplier}")
        lines.append("")
    return "\n".join(lines).rstrip()


def validated_menu_choice(
    input_func: Callable[[str], str],
    minimum: int = 1,
    maximum: int = 5,
) -> int:
    if minimum > maximum:
        raise ValueError("minimum must not be greater than maximum")
    while True:
        try:
            choice = int(input_func(f"Choose an option ({minimum}-{maximum}): "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum <= choice <= maximum:
            return choice
        print(f"Please choose a number from {minimum} to {maximum}.")


def calendar_text(year: int) -> str:
    if year < 1:
        raise ValueError("year must be positive")

    lines = []
    for month in range(1, 13):
        lines.append(month_name[month])
        lines.append("Mon Tue Wed Thu Fri Sat Sun")
        first_weekday = date(year, month, 1).weekday()
        days_in_month = (
            date(year + (month == 12), (month % 12) + 1, 1)
            - date(year, month, 1)
        ).days
        cells = ["--"] * first_weekday
        cells.extend(f"{day:02}" for day in range(1, days_in_month + 1))
        cells.extend(["--"] * (-len(cells) % 7))
        for start in range(0, len(cells), 7):
            lines.append(" ".join(cells[start : start + 7]))
        lines.append("")
    return "\n".join(lines).rstrip()


def shape_one(height: int) -> str:
    if height < 0:
        raise ValueError("height must not be negative")
    return "\n".join("X" * row for row in range(1, height + 1))


def shape_two(height: int) -> str:
    if height < 0:
        raise ValueError("height must not be negative")
    return "\n".join(
        " " * (height - row) + "X" * (2 * row - 1)
        for row in range(1, height + 1)
    )


def shape_three(height: int) -> str:
    if height < 0:
        raise ValueError("height must not be negative")
    lines = []
    for row in range(height):
        left_spaces = " " * row
        gap = " " * (2 * (height - row - 1))
        lines.append(f"{left_spaces}XXXX{gap}XXXX")
    return "\n".join(lines)


def welcome() -> str:
    return "Welcome to Python Functions"


def greet(name: str = "Guest") -> str:
    return f"Hello {name}"


def student_details(name: str, course: str, level: int) -> str:
    return f"Student: {name}\nCourse: {course}\nLevel: {level}"


def add_numbers(a: float, b: float) -> float:
    return a + b


def rectangle_area(length: float, width: float) -> float:
    return length * width


def calculate_average(*marks: float) -> float:
    if not marks:
        raise ValueError("at least one mark is required")
    return sum(marks) / len(marks)


def largest_of_two(a: float, b: float) -> float:
    return max(a, b)


def discounted_price(price: float, discount: float = 0) -> float:
    if price < 0 or not 0 <= discount <= 100:
        raise ValueError("price must be non-negative and discount must be 0-100")
    return price * (1 - discount / 100)


def total_marks(*marks: float) -> float:
    return sum(marks)


def highest_value(*numbers: float) -> float:
    if not numbers:
        raise ValueError("at least one number is required")
    return max(numbers)


def convert_to_seconds(minutes: float) -> float:
    return minutes * 60


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def count_vowels(word: str) -> int:
    return sum(character.lower() in "aeiou" for character in word)


def even_or_odd(number: int) -> str:
    return "even" if number % 2 == 0 else "odd"


def largest_in_list(values: Iterable[float]) -> float:
    values = list(values)
    if not values:
        raise ValueError("at least one value is required")
    return max(values)


def student_report(name: str, *marks: float) -> str:
    average = calculate_average(*marks)
    result = "PASS" if average >= 40 else "FAIL"
    return (
        "Student Report\n"
        "-------------------------\n"
        f"Name: {name}\n"
        f"Average Mark: {average:.1f}\n"
        f"Result: {result}"
    )


def main() -> None:
    print(number_grid())
    print()
    print(student_report("Alice", 65, 72, 81))


if __name__ == "__main__":
    main()