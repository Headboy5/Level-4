# Week 5: password protection using a for loop and three attempts.

correct_password = "password123"
attempts = 3

for attempt in range(attempts):
    password_input = input("Enter your password: ").strip()

    if password_input == correct_password:
        print("You have successfully logged on.")
        break

    attempts -= 1
    if attempts == 0:
        print("Locked out. Please contact the system administrator.")
    else:
        print(f"Incorrect password. You have {attempts} attempt(s) left.")
