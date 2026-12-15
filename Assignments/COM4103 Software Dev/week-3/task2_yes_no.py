# Week 3, Task 2: repeatedly validate a yes/no answer.

while True:
    answer = input("Are you sure you want to delete the record? (y/n): ").strip().lower()

    if answer in ("y", "n"):
        break

    print("Sorry, you must answer 'y' or 'n'.")

if answer == "y":
    print("Record was deleted.")
else:
    print("Record was not deleted.")
