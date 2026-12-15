# COM4103 - Week 5 Lab

This folder contains the Week 5 core, practice, and advanced tasks.

- `task_password.py`: three-attempt password validation with a loop break.
- `task_shapes.py`: nested-loop boxes and T/L shapes.
- `task_number_grid.py`: continuous two-digit 7 by 5 number grid.
- `task_practice.py`: all five practice exercises.
- `task_calendar.py`: Monday-first calendar for a validated year.

## Testing

| Program | Valid input | Invalid input | Boundary test |
|---|---|---|---|
| Password | `password123` | two wrong passwords | first, second, and third attempts |
| Shapes | Run | N/A | N/A |
| Number grid | Run | N/A | verify `01` through `35` |
| Practice | ages `17`, `18`, `66`; guess 1-100; choice `5` | text, negative, out-of-range | age boundaries |
| Calendar | `2023`, `1996` | `text`, `10000` | `1`, `9999` |
