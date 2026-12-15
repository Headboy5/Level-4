# Week 6: integrated Library Book Management System.

# Start the library with three book titles.
libraryBooks = [
    "Python Basics",
    "Data Science",
    "Web Development",
]
backupBooksList = None


# Display every book and its index, or report an empty library.
def displayBooks(libraryBooks):
    if not libraryBooks:
        print("No books available")
        return
    for bookIndex, bookTitle in enumerate(libraryBooks):
        print(f"{bookIndex}: {bookTitle}")


# Add one book to the end of the list.
def addBook(libraryBooks, bookTitle):
    if not bookTitle.strip():
        print("Book title cannot be empty")
        return False
    libraryBooks.append(bookTitle.strip())
    print("Book added successfully")
    return True


def addMultipleBooks(libraryBooks, newBooks):
    validBooks = [book.strip() for book in newBooks if book.strip()]
    if not validBooks:
        print("No valid book titles supplied")
        return
    libraryBooks.extend(validBooks)
    print("Books added successfully")


# Insert a book at a valid list position.
def insertBook(libraryBooks, bookIndex, bookTitle):
    if not 0 <= bookIndex <= len(libraryBooks):
        print("Invalid index")
        return False
    if not bookTitle.strip():
        print("Book title cannot be empty")
        return False
    libraryBooks.insert(bookIndex, bookTitle.strip())
    print("Book inserted successfully")
    return True


# Search for the first matching book title.
def searchBook(libraryBooks, bookTitle):
    searchText = bookTitle.strip().lower()
    for bookIndex, title in enumerate(libraryBooks):
        if searchText in title.lower():
            return bookIndex
    return -1


def countBooks(libraryBooks, bookTitle):
    searchText = bookTitle.strip().lower()
    return sum(title.lower() == searchText for title in libraryBooks)


def linearSearchBook(libraryBooks, bookTitle):
    searchText = bookTitle.strip().lower()
    matchingIndices = []
    for bookIndex, title in enumerate(libraryBooks):
        if searchText in title.lower():
            matchingIndices.append(bookIndex)
    return matchingIndices


# Remove one or all matching books by title.
def removeBook(libraryBooks, bookTitle, removeAll=False):
    matchingIndices = linearSearchBook(libraryBooks, bookTitle)
    if not matchingIndices:
        print("Book not found")
        return False

    if removeAll:
        libraryBooks[:] = [
            title
            for title in libraryBooks
            if title.lower() != bookTitle.strip().lower()
        ]
        print("All matching books removed")
    else:
        libraryBooks.pop(matchingIndices[0])
        print("Book removed successfully")
    return True


def removeBookAt(libraryBooks, bookIndex):
    if not 0 <= bookIndex < len(libraryBooks):
        print("Invalid index")
        return None
    removedBook = libraryBooks.pop(bookIndex)
    print("Removed:", removedBook)
    return removedBook


def clearBooks(libraryBooks):
    libraryBooks.clear()
    print("All books removed")


# Sort books alphabetically in either direction.
def sortBooks(libraryBooks, reverse=False):
    libraryBooks.sort(key=str.lower, reverse=reverse)
    print(
        "Books sorted in descending order" if reverse else "Books sorted alphabetically"
    )


def sortBooksDescending(libraryBooks):
    sortBooks(libraryBooks, reverse=True)


def reverseBooks(libraryBooks):
    libraryBooks.reverse()
    print("Book order reversed")


# Make a separate copy of the library for later restore.
def backupBooks(libraryBooks):
    backup = libraryBooks.copy()
    print("Backup created successfully")
    return backup


def restoreBooks(libraryBooks, backupBooksList):
    libraryBooks.clear()
    libraryBooks.extend(backupBooksList)
    print("Library restored successfully")


def findDuplicates(libraryBooks):
    duplicates = {}
    for title in libraryBooks:
        normalTitle = title.lower()
        duplicates[normalTitle] = duplicates.get(normalTitle, 0) + 1
    return {title: count for title, count in duplicates.items() if count > 1}


def removeDuplicates(libraryBooks):
    seen = set()
    uniqueBooks = []
    for title in libraryBooks:
        normalTitle = title.lower()
        if normalTitle not in seen:
            seen.add(normalTitle)
            uniqueBooks.append(title)
    libraryBooks[:] = uniqueBooks
    print("Duplicate copies removed; one copy of each title remains")


def readIndex(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Error: please enter an integer index")
        return None


# Display all library actions available to the user.
def showMenu():
    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Display books")
    print("2. Add a book")
    print("3. Add multiple books")
    print("4. Insert a book")
    print("5. Remove a book")
    print("6. Remove book by position")
    print("7. Search for books")
    print("8. Count book copies")
    print("9. Sort ascending")
    print("10. Sort descending")
    print("11. Reverse books")
    print("12. Backup library")
    print("13. Restore library")
    print("14. Clear library")
    print("15. Identify duplicates")
    print("16. Remove duplicate copies")
    print("17. Clear temporary copy demonstration")
    print("0. Exit")


# Connect menu choices to the library functions.
def main():
    global backupBooksList

    while True:
        showMenu()
        menuChoice = input("Enter your choice: ").strip()

        match menuChoice:
            case "1":
                displayBooks(libraryBooks)
            case "2":
                addBook(libraryBooks, input("Enter book title: "))
            case "3":
                titles = input("Enter titles separated by commas: ").split(",")
                addMultipleBooks(libraryBooks, titles)
            case "4":
                bookIndex = readIndex("Enter insertion index: ")
                if bookIndex is not None:
                    insertBook(libraryBooks, bookIndex, input("Enter book title: "))
            case "5":
                removeBook(libraryBooks, input("Enter title to remove: "))
            case "6":
                bookIndex = readIndex("Enter position to remove: ")
                if bookIndex is not None:
                    removeBookAt(libraryBooks, bookIndex)
            case "7":
                title = input("Enter title or partial title to search: ")
                matches = linearSearchBook(libraryBooks, title)
                if matches:
                    print("Matches:")
                    for bookIndex in matches:
                        print(f"{bookIndex}: {libraryBooks[bookIndex]}")
                else:
                    print("Book not found")
            case "8":
                title = input("Enter exact title to count: ")
                print("Number of copies:", countBooks(libraryBooks, title))
            case "9":
                sortBooks(libraryBooks)
                displayBooks(libraryBooks)
            case "10":
                sortBooksDescending(libraryBooks)
                displayBooks(libraryBooks)
            case "11":
                reverseBooks(libraryBooks)
                displayBooks(libraryBooks)
            case "12":
                backupBooksList = backupBooks(libraryBooks)
            case "13":
                if backupBooksList is None:
                    print("No backup available")
                else:
                    restoreBooks(libraryBooks, backupBooksList)
            case "14":
                confirmation = input("Clear the library? (y/n): ").strip().lower()
                if confirmation == "y":
                    clearBooks(libraryBooks)
                else:
                    print("Clear cancelled")
            case "15":
                duplicates = findDuplicates(libraryBooks)
                if duplicates:
                    for title, count in duplicates.items():
                        print(f"{title}: {count} copies")
                else:
                    print("No duplicate titles")
            case "16":
                removeDuplicates(libraryBooks)
                displayBooks(libraryBooks)
            case "17":
                temporaryCopy = libraryBooks.copy()
                temporaryCopy.clear()
                print("Temporary copy:", temporaryCopy)
                print("Main library remains:", libraryBooks)
            case "0":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()
