# Actual Program Test Results

Tested on 18 December 2026. The inputs shown below were entered into each submitted Python program. The first menu is shown in full; repeated menu displays are replaced by the option chosen, as requested for a concise console transcript.

## Week 4 - Lists and Loops

```text
COM4103 Week 4 Exercises
1. Display weekdays individually
2. Display weekdays with a loop
3. Display the first letter of a name
4. Display weekdays beginning with S or T
5. Display weekday initials
6. Sum the worksheet list
7. Read and reverse a list
8. Plus Minus
9. Draw a circle
0. Exit
Choose an exercise: 3
Enter your first name: Alice
A

Choose an exercise: 4
Sunday
Tuesday
Thursday
Saturday

Choose an exercise: 5
S
M
T
W
T
F
S

Choose an exercise: 6
The sum of your array elements is: 116

Choose an exercise: 7
How many numbers are in the list? 3
Enter number 1: 10
Enter number 2: 20
Enter number 3: 30
List in reverse order:
30
20
10
Sorted list: [10, 20, 30]

Choose an exercise: 8
0.400000
0.400000
0.200000

Choose an exercise: 9
Enter the circle radius: 5
     X
  XXXXXX
 XXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
 XXXXXXXX
  XXXXXX
     X

Choose an exercise: 0
Goodbye
```

PASS: first-name initial, selected weekdays, weekday initials, worksheet sum, list reversal and sorting, plus-minus ratios, circle drawing, and exit.

### Week 4 invalid input

```text
Choose an exercise: 7
How many numbers are in the list? abc
Please enter a whole number.
How many numbers are in the list? 0
List size must be greater than zero.
How many numbers are in the list? 3
Enter number 1: abc
Please enter a whole number.
Enter number 1: 10
Enter number 2: 20
Enter number 3: 30
List in reverse order:
30
20
10
Sorted list: [10, 20, 30]

Choose an exercise: 9
Enter the circle radius: abc
Please enter a whole number.
Enter the circle radius: 0
Radius must be at least 1.
Enter the circle radius: 5
     X
  XXXXXX
 XXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
 XXXXXXXX
  XXXXXX
     X
```

PASS: invalid list size, invalid list value, invalid radius text, and zero radius were rejected with prompts instead of program exceptions.

## Week 5 - Nested Loops and Functions

### Password and menu exercises

```text
COM4103 Week 5 Lab
1. Password protection
2. Nested-loop shapes
3. Number grid
4. Practice tasks
5. Standard calendar
6. Functions lab
0. Exit
Choose 0-6: 1
Enter your password: wrong
Incorrect password. You have 2 attempt(s) left.
Enter your password: password123
You have successfully logged on.

Choose 0-6: 2
10 x 20 box
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXX

10 x 5 box
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX

L shape
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX

T shape
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
XXXXXXXXXXXXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX
     XXXXX

Choose 0-6: 3
01 02 03 04 05 06 07
08 09 10 11 12 13 14
15 16 17 18 19 20 21
22 23 24 25 26 27 28
29 30 31 32 33 34 35
```

PASS: password success, nested shapes, and number grid.

### Practice tasks

For a deterministic run, the random generator was seeded with `18`. The target was `24`; the guesses were `18` and `24`.

```text
Choose 0-6: 4
The number of files is 1, the file size is [1000].
Enter your age: 18
You are an adult.
Guess a number from 1 to 100: 18
The correct number is higher.
Guess a number from 1 to 100: 24
Correct: you guessed the number!

12 times table:
12 x 1 = 12
12 x 2 = 24
12 x 3 = 36
12 x 4 = 48
12 x 5 = 60
12 x 6 = 72
12 x 7 = 84
12 x 8 = 96
12 x 9 = 108
12 x 10 = 120
12 x 11 = 132
12 x 12 = 144

All times tables:
 1 x  1 =   1
 1 x  2 =   2
 1 x  3 =   3
 1 x  4 =   4
 1 x  5 =   5
 1 x  6 =   6
 1 x  7 =   7
 1 x  8 =   8
 1 x  9 =   9
 1 x 10 =  10
 1 x 11 =  11
 1 x 12 =  12
 2 x  1 =   2
 2 x  2 =   4
 2 x  3 =   6
 2 x  4 =   8
 2 x  5 =  10
 2 x  6 =  12
 2 x  7 =  14
 2 x  8 =  16
 2 x  9 =  18
 2 x 10 =  20
 2 x 11 =  22
 2 x 12 =  24
 3 x  1 =   3
 3 x  2 =   6
 3 x  3 =   9
 3 x  4 =  12
 3 x  5 =  15
 3 x  6 =  18
 3 x  7 =  21
 3 x  8 =  24
 3 x  9 =  27
 3 x 10 =  30
 3 x 11 =  33
 3 x 12 =  36
 4 x  1 =   4
 4 x  2 =   8
 4 x  3 =  12
 4 x  4 =  16
 4 x  5 =  20
 4 x  6 =  24
 4 x  7 =  28
 4 x  8 =  32
 4 x  9 =  36
 4 x 10 =  40
 4 x 11 =  44
 4 x 12 =  48
 5 x  1 =   5
 5 x  2 =  10
 5 x  3 =  15
 5 x  4 =  20
 5 x  5 =  25
 5 x  6 =  30
 5 x  7 =  35
 5 x  8 =  40
 5 x  9 =  45
 5 x 10 =  50
 5 x 11 =  55
 5 x 12 =  60
 6 x  1 =   6
 6 x  2 =  12
 6 x  3 =  18
 6 x  4 =  24
 6 x  5 =  30
 6 x  6 =  36
 6 x  7 =  42
 6 x  8 =  48
 6 x  9 =  54
 6 x 10 =  60
 6 x 11 =  66
 6 x 12 =  72
 7 x  1 =   7
 7 x  2 =  14
 7 x  3 =  21
 7 x  4 =  28
 7 x  5 =  35
 7 x  6 =  42
 7 x  7 =  49
 7 x  8 =  56
 7 x  9 =  63
 7 x 10 =  70
 7 x 11 =  77
 7 x 12 =  84
 8 x  1 =   8
 8 x  2 =  16
 8 x  3 =  24
 8 x  4 =  32
 8 x  5 =  40
 8 x  6 =  48
 8 x  7 =  56
 8 x  8 =  64
 8 x  9 =  72
 8 x 10 =  80
 8 x 11 =  88
 8 x 12 =  96
 9 x  1 =   9
 9 x  2 =  18
 9 x  3 =  27
 9 x  4 =  36
 9 x  5 =  45
 9 x  6 =  54
 9 x  7 =  63
 9 x  8 =  72
 9 x  9 =  81
 9 x 10 =  90
 9 x 11 =  99
 9 x 12 = 108
10 x  1 =  10
10 x  2 =  20
10 x  3 =  30
10 x  4 =  40
10 x  5 =  50
10 x  6 =  60
10 x  7 =  70
10 x  8 =  80
10 x  9 =  90
10 x 10 = 100
10 x 11 = 110
10 x 12 = 120
11 x  1 =  11
11 x  2 =  22
11 x  3 =  33
11 x  4 =  44
11 x  5 =  55
11 x  6 =  66
11 x  7 =  77
11 x  8 =  88
11 x  9 =  99
11 x 10 = 110
11 x 11 = 121
11 x 12 = 132
12 x  1 =  12
12 x  2 =  24
12 x  3 =  36
12 x  4 =  48
12 x  5 =  60
12 x  6 =  72
12 x  7 =  84
12 x  8 =  96
12 x  9 = 108
12 x 10 = 120
12 x 11 = 132
12 x 12 = 144

Choose 0-6: 0
Goodbye
```

PASS: age classification, guessing, 12-times table, all-times-tables loop, and exit.

### Functions lab

```text
Choose 0-6: 6
Welcome to Python Functions
Hello Guest
Hello Sarah
John 20
Name: Alex
Course: Software Development
Level: 4
Add: 15
Rectangle area: 12
Average: 72.66666666666667
Highest number: 75
Minutes in seconds: 300
Celsius to Fahrenheit: 68.0
Vowels: 3
Number result: EVEN
Enter the student name: Alice
Enter assessment mark 1: 65
Enter assessment mark 2: 72
Enter assessment mark 3: 81
Student Report
-------------------------
Name: Alice
Average Mark: 72.7
Result: PASS
```

PASS: default and keyword arguments, `*args`, conversions, calculations, and student grade report.

## Week 6 - Library Management

```text
===== LIBRARY MANAGEMENT =====
1. Display books
2. Add a book
3. Add multiple books
4. Insert a book
5. Remove a book
6. Remove book by position
7. Search for books
8. Count book copies
9. Sort ascending
10. Sort descending
11. Reverse books
12. Backup library
13. Restore library
14. Clear library
15. Identify duplicates
16. Remove duplicate copies
17. Clear temporary copy demonstration
0. Exit
Enter your choice: 1
0: Python Basics
1: Data Science
2: Web Development

Enter your choice: 2
Enter book title: Python Basics
Book added successfully

Enter your choice: 3
Enter titles separated by commas: A,B,C
Books added successfully

Enter your choice: 7
Enter title or partial title to search: python
Matches:
0: Python Basics
3: Python Basics

Enter your choice: 8
Enter exact title to count: Python Basics
Number of copies: 2

Enter your choice: 12
Backup created successfully

Enter your choice: 13
Library restored successfully

Enter your choice: 15
python basics: 2 copies

Enter your choice: 16
Duplicate copies removed; one copy of each title remains
0: Python Basics
1: Data Science
2: Web Development
3: A
4: B
5: C

Enter your choice: 0
Goodbye!
```

PASS: display, add, add-multiple, partial search, copy count, backup, restore, duplicate handling, and exit.

## Week 7 - String Manipulation

```text
String Manipulation Lab
1. Enter a word
2. Split/join a comma-separated line
3. Play stage 4 game
0. Exit
Choose 1-3 or 0 to exit: 1
Enter a word: PyThOn
Upper: PYTHON
Lower: python
Capitalized: Python
Title: Python
Swapcase: pYtHoN
Reversed: nOhTyP
Length: 6
Contains 'a': False
Trimmed: PyThOn
Left trim: PyThOn
Right trim: PyThOn
Replaced: PyThOn
Count of 'a': 0
Starts with 'py': False
Ends with 'on': False
Split: ['PyThOn']
Joined: PyThOn
Lines: ['PyThOn']
Clean: python
Padded: 00042

Choose 1-3 or 0 to exit: 2
Enter comma-separated text: alpha,beta,gamma
Split: ['alpha', 'beta', 'gamma']
Joined: alpha-beta-gamma
Lines: ['alpha,beta,gamma']
Clean: alpha,beta,gamma
Padded: 00042

Choose 1-3 or 0 to exit: 3
Type this word in uppercase: PYTHON
Answer: WRONG
Incorrect. <hidden>
Type this word in uppercase: CASTLE
Answer: WRONG
Incorrect. <hidden>
Type this word in uppercase: GUITAR
Answer: WRONG
Incorrect. <hidden>
Type this word in uppercase: UMBRELLA
Answer: WRONG
Incorrect. <hidden>
Type this word in uppercase: DINOSAUR
Answer: WRONG
Incorrect. <hidden>
Score: 0/5

Choose 1-3 or 0 to exit: 0
Goodbye
```

PASS: string methods, split/join, split-lines, zfill, and game scoring. The score `0/5` was the expected result for the incorrect-answer test.

## Week 8 - Lost Kingdom

```text
Lost Kingdom Treasure Hunt
1. Create password
2. Calculate treasure
3. Analyse gold
4. Sort treasures
5. Prepare expedition
6. Calculate power
7. Crystal sequence
8. Treasure vault
0. Exit
Choose 0-8: 1
Enter traveller name: Alex
ALEX-100

Choose 0-8: 2
60

Choose 0-8: 3
(60, 3, 30, 10, 20.0)

Choose 0-8: 4
[('Diamond', 300, 1), ('Emerald', 80, 5), ('Pearl', 60, 8), ('Ruby', 120, 3), ('Sapphire', 150, 2)]
[('Diamond', 300, 1), ('Sapphire', 150, 2), ('Ruby', 120, 3), ('Emerald', 80, 5), ('Pearl', 60, 8)]

Choose 0-8: 5
({'travellerName': 'Alex', 'equipment': ['Sword', 'Map'], 'destination': 'Forest'}, 10.0, 2)

Choose 0-8: 6
32

Choose 0-8: 7
[1, 3, 5, 7, 9]

Choose 0-8: 8
([10.0, 20.0, 30.0], 60.0, 3, 20.0, 30.0, 6)

Choose 0-8: 0
Goodbye
```

PASS: password, treasure, gold, sorting, expedition, power, crystal sequence, treasure vault, and exit.

## Week 9 - CityBikeGo

```text
CityBikeGo Data Analysis
1. Customer summary
2. Station summary
3. Full report
4. Set and structure conversions
0. Exit
Choose 0-4: 1
CityBikeGo Customer Summary
Unique customers: 6
Regular customers: ['Ali', 'Ben', 'Cara']
New customers: ['Ella', 'Frank']
Inactive customers: ['Dana']

Choose 0-4: 2
CityBikeGo Station Summary
StationA: 2 bookings, 1 unique customers
StationB: 2 bookings, 2 unique customers
StationC: 1 bookings, 1 unique customers
Most active station: StationA

Choose 0-4: 3
CityBikeGo Monthly Summary
==========================
CityBikeGo Customer Summary
Unique customers: 6
Regular customers: ['Ali', 'Ben', 'Cara']
New customers: ['Ella', 'Frank']
Inactive customers: ['Dana']
Customer cycling hours:
Ali: 5 hours, 2 rides
Ben: 1 hours, 1 rides
Cara: 2 hours, 1 rides
Ella: 2 hours, 1 rides
CityBikeGo Station Summary
StationA: 2 bookings, 1 unique customers
StationB: 2 bookings, 2 unique customers
StationC: 1 bookings, 1 unique customers
Most active station: StationA
Loyal customers in bookings: ['Ali', 'Cara']

Choose 0-4: 4
Set relationship checks: True True True
Tuple count: 5
Dictionary entry count: 4

Choose 0-4: 0
Goodbye
```

PASS: customer categories, station totals, monthly report, loyal customers, set relationships, tuple count, and dictionary count.

## Week 10 - Patient Security System

### Successful PII and unchanged-record test

```text
Username: drSmith
Password: Cardiology123
Login successful.

Hospital PII Security System
1: Enter or update patient details
2: Encrypt patient data
3: Decrypt patient data
4: Convert patient data
5: Show staff identity and permissions
6: Exit system
Choose 1-6: 1
Full name: Alice Example
Date of birth (YYYY-MM-DD): 2000-01-02
Place of birth: London
Country of birth: UK
Full address: 10 Example Road
Patient PII stored in memory.

Choose 1-6: 2
Patient PII encrypted with a Caesar cipher shift of 3.
Encrypted data is linked to: drSmith@hospital.nhs

Choose 1-6: 3
Simulate tampering by changing the encrypted record? (y/n): n
Data integrity check passed: patient record appears unchanged.
Decrypted PII: Name: Alice Example|DOB: 2000-01-02|Place of birth: London|Country of birth: UK|Address: 10 Example Road

Choose 1-6: 5
Identity: drSmith@hospital.nhs
Role: doctor
Department: cardiology
Permissions: enter data, encrypt, decrypt patient PII

Choose 1-6: 6
System exiting.
```

PASS: successful login, PII entry, encryption, unchanged integrity check, decryption, identity and permissions, and exit.

### Login lockout test

```text
Username: wrong
Password: wrong
Invalid login. 2 attempt(s) remaining.
Username: wrong
Password: wrong
Invalid login. 1 attempt(s) remaining.
Username: wrong
Password: wrong
Too many failed attempts. System exiting.
```

PASS: login failure counts and lockout after three attempts.

### Tampering test

```text
Username: drSmith
Password: Cardiology123
Login successful.

Choose 1-6: 1
Full name: Alice Example
Date of birth (YYYY-MM-DD): 2000-01-02
Place of birth: London
Country of birth: UK
Full address: 10 Example Road
Patient PII stored in memory.

Choose 1-6: 2
Patient PII encrypted with a Caesar cipher shift of 3.
Encrypted data is linked to: drSmith@hospital.nhs

Choose 1-6: 3
Simulate tampering by changing the encrypted record? (y/n): y
Encrypted record changed for testing.
Warning: patient record may have been altered.

Choose 1-6: 6
System exiting.
```

PASS: successful login, PII encryption, tampering simulation, integrity warning, and exit.
