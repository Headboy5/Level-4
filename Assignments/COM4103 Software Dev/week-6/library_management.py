# Week 6: integrated Library Book Management System.

libraryBooks = [
    "Python Basics",
    "Data Science",
    "Web Development",
]
backupBooksList = None


def displayBooks(libraryBooks):
    if not libraryBooks:
        print("No books available")
        return
    for bookIndex, bookTitle in enumerate(libraryBooks):
        print(f"{bookIndex}: {bookTitle}")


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


def removeBook(libraryBooks, bookTitle, removeAll=False):
    matchingIndices = linearSearchBook(libraryBooks, bookTitle)
    if not matchingIndices:
        print("Book not found")
        return False

    if removeAll:
        libraryBooks[:] = [title for title in libraryBooks if title.lower() != bookTitle.strip().lower()]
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


def sortBooks(libraryBooks, reverse=False):
    libraryBooks.sort(key=str.lower, reverse=reverse)
    print("Books sorted in descending order" if reverse else "Books sorted alphabetically")


def sortBooksDescending(libraryBooks):
    sortBooks(libraryBooks, reverse=True)


def reverseBooks(libraryBooks):
    libraryBooks.reverse()
    print("Book order reversed")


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


def main():
    global backupBooksList

    while True:
        showMenu()
        menuChoice = input("Enter your choice: ").strip()

        if menuChoice == "1":
            displayBooks(libraryBooks)
        elif menuChoice == "2":
            addBook(libraryBooks, input("Enter book title: "))
        elif menuChoice == "3":
            titles = input("Enter titles separated by commas: ").split(",")
            addMultipleBooks(libraryBooks, titles)
        elif menuChoice == "4":
            bookIndex = readIndex("Enter insertion index: ")
            if bookIndex is not None:
                insertBook(libraryBooks, bookIndex, input("Enter book title: "))
        elif menuChoice == "5":
            title = input("Enter title to remove: ")
            removeBook(libraryBooks, title)
        elif menuChoice == "6":
            bookIndex = readIndex("Enter position to remove: ")
            if bookIndex is not None:
                removeBookAt(libraryBooks, bookIndex)
        elif menuChoice == "7":
            title = input("Enter title or partial title to search: ")
            matches = linearSearchBook(libraryBooks, title)
            if matches:
                print("Matches:")
                for bookIndex in matches:
                    print(f"{bookIndex}: {libraryBooks[bookIndex]}")
            else:
                print("Book not found")
        elif menuChoice == "8":
            title = input("Enter exact title to count: ")
            print("Number of copies:", countBooks(libraryBooks, title))
        elif menuChoice == "9":
            sortBooks(libraryBooks)
            displayBooks(libraryBooks)
        elif menuChoice == "10":
            sortBooksDescending(libraryBooks)
            displayBooks(libraryBooks)
        elif menuChoice == "11":
            reverseBooks(libraryBooks)
            displayBooks(libraryBooks)
        elif menuChoice == "12":
            backupBooksList = backupBooks(libraryBooks)
        elif menuChoice == "13":
            if backupBooksList is None:
                print("No backup available")
            else:
                restoreBooks(libraryBooks, backupBooksList)
        elif menuChoice == "14":
            confirmation = input("Clear the library? (y/n): ").strip().lower()
            if confirmation == "y":
                clearBooks(libraryBooks)
            else:
                print("Clear cancelled")
        elif menuChoice == "15":
            duplicates = findDuplicates(libraryBooks)
            if duplicates:
                for title, count in duplicates.items():
                    print(f"{title}: {count} copies")
            else:
                print("No duplicate titles")
        elif menuChoice == "16":
            removeDuplicates(libraryBooks)
            displayBooks(libraryBooks)
        elif menuChoice == "17":
            temporaryCopy = libraryBooks.copy()
            temporaryCopy.clear()
            print("Temporary copy:", temporaryCopy)
            print("Main library remains:", libraryBooks)
        elif menuChoice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
