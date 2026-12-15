STUDENT_NAMES = [
    "Alyson",
    "Ben",
    "Charis",
    "Charls",
    "David",
    "Diana",
    "Emma",
    "Eve",
    "Frank",
    "George",
    "Grace",
    "Harry",
    "Henry",
    "Ian",
    "Jack",
    "James",
    "Kate",
    "Katie",
    "Luck",
    "Mannus",
    "Mark",
    "Noah",
    "Peter",
    "Ryan",
    "Steve",
    "Tim",
]

SELECTION_NUMBERS = [11, 41, 2, 68, 23, 54, 26, 72, 8, 91, 15, 37]
BUBBLE_NUMBERS = [9, 8, 5, 3, 11, 7]


def linearSearch(items: list[str], target: str) -> int:
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binarySearchWithTrace(items: list[str], target: str) -> tuple[int, list[dict[str, object]]]:
    left = 0
    right = len(items) - 1
    steps = []

    while left <= right:
        middle = (left + right) // 2
        comparison = items[middle]
        steps.append(
            {
                "range": (left, right),
                "middle": middle,
                "value": comparison,
                "decision": (
                    "Found"
                    if comparison == target
                    else "Search right"
                    if comparison < target
                    else "Search left"
                ),
            }
        )
        if comparison == target:
            return middle, steps
        if comparison < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1, steps


def selectionSortWithTrace(numbers: list[int]) -> tuple[list[int], list[list[int]]]:
    values = numbers.copy()
    passes = []
    for first in range(len(values) - 1):
        smallest = first
        for current in range(first + 1, len(values)):
            if values[current] < values[smallest]:
                smallest = current
        values[first], values[smallest] = values[smallest], values[first]
        passes.append(values.copy())
    return values, passes


def bubbleSortWithTrace(numbers: list[int]) -> tuple[list[int], list[list[int]]]:
    values = numbers.copy()
    passes = []
    for last in range(len(values) - 1, 0, -1):
        swapped = False
        for current in range(last):
            if values[current] > values[current + 1]:
                values[current], values[current + 1] = values[current + 1], values[current]
                swapped = True
        passes.append(values.copy())
        if not swapped:
            break
    return values, passes


def insertionSortWithTrace(numbers: list[int]) -> tuple[list[int], list[list[int]]]:
    values = numbers.copy()
    passes = []
    for current in range(1, len(values)):
        key = values[current]
        position = current - 1
        while position >= 0 and values[position] > key:
            values[position + 1] = values[position]
            position -= 1
        values[position + 1] = key
        passes.append(values.copy())
    return values, passes


def printSearchTasks() -> None:
    linearIndex = linearSearch(STUDENT_NAMES, "Peter")
    binaryIndex, steps = binarySearchWithTrace(STUDENT_NAMES, "Peter")

    print(f"Linear search: Peter found at index {linearIndex}.")
    print("Binary search trace:")
    print("Step | Range | Middle index | Value | Decision")
    for step, detail in enumerate(steps, start=1):
        print(
            f"{step:>4} | {detail['range']} | {detail['middle']:>12} | "
            f"{detail['value']:<6} | {detail['decision']}"
        )
    print(f"Binary search: Peter found at index {binaryIndex}.")
    print("Binary search is more efficient here because it needs 3 comparisons instead of 23.")


def printSortTasks() -> None:
    selectionSorted, selectionPasses = selectionSortWithTrace(SELECTION_NUMBERS)
    bubbleSorted, bubblePasses = bubbleSortWithTrace(BUBBLE_NUMBERS)
    insertionSorted, insertionPasses = insertionSortWithTrace(SELECTION_NUMBERS)

    print("Selection sort")
    print("Initial:", SELECTION_NUMBERS)
    for step, values in enumerate(selectionPasses, start=1):
        print(f"Pass {step}: {values}")
    print("Sorted:", selectionSorted)

    print("\nBubble sort")
    print("Initial:", BUBBLE_NUMBERS)
    for step, values in enumerate(bubblePasses, start=1):
        print(f"Pass {step}: {values}")
    print("Sorted:", bubbleSorted)

    print("\nInsertion sort")
    print("Initial:", SELECTION_NUMBERS)
    for step, values in enumerate(insertionPasses, start=1):
        print(f"Pass {step}: {values}")
    print("Sorted:", insertionSorted)


def main() -> None:
    while True:
        print("\nCOM4043 Week 8 Lab 1")
        print("1. Linear and binary search")
        print("2. Selection, bubble, and insertion sort")
        print("0. Exit")
        choice = input("Choose an option: ")

        match choice:
            case "1":
                printSearchTasks()
            case "2":
                printSortTasks()
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice. Select 0, 1, or 2.")


if __name__ == "__main__":
    main()