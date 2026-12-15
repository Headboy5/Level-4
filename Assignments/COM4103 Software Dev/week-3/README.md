# COM4103 - Week 3 Lab

This folder contains all five Week 3 lab tasks.

- `task1_loops.py`: for loops for 1-10, odd numbers, and descending even numbers.
- `task2_yes_no.py`: case-insensitive yes/no input validation.
- `task3_birth_year.py`: integer and range validation for a birth year.
- `task4_calculator.py`: validated arithmetic for addition, subtraction, multiplication, and division.
- `task5_calendar.py`: year validation, month/day calendar output, and birth weekday calculation.

## Testing

Run each file with Python, enter the listed test values, and confirm the output.

| Program | Valid input test | Invalid input test | Boundary test |
|---|---|---|---|
| Task 1 | Run | N/A | 1 and 10; 9 and 49; 100 and 52 |
| Task 2 | `y`, `n`, `Y`, `N` | `xyz`, blank | N/A |
| Task 3 | `1990` | `Not telling`, `2048` | `1900`, `2011` |
| Task 4 | `12 + 3`, division | `abc`, `/ 0` | `0`, negative numbers |
| Task 5 | Year `2011`, date `15/10/2023` | `text`, `10000`, invalid date | `1`, `9999` |
