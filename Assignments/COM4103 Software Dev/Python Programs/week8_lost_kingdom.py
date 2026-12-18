# Week 8: Lost Kingdom treasure hunt functions.


def createPassword(travellerName, secretNumber=100, kingdomName=None):
    password = f"{travellerName.upper()}-{secretNumber}"
    if kingdomName:
        password = f"{kingdomName.upper()}-{password}"
    return password


# Calculate and adjust the total for any number of treasure values.
def calculateTreasure(*treasureValues, fee=0, multiplier=1):
    return sum(treasureValues) * multiplier - fee


# Return five totals from the supplied coin values.
def analyseGold(*coinValues, multiplier=1):
    multiplied = tuple(value * multiplier for value in coinValues)
    if not multiplied:
        return 0, 0, None, None, 0
    total = sum(multiplied)
    count = len(multiplied)
    return total, count, max(multiplied), min(multiplied), total / count


# Store the treasure records used by the sorting challenges.
treasures = [
    ("Ruby", 120, 3),
    ("Emerald", 80, 5),
    ("Diamond", 300, 1),
    ("Sapphire", 150, 2),
    ("Pearl", 60, 8),
]


def prepareExpedition(
    travellerName, *equipment, duration=1, foodCost=10, discount=0, **settings
):
    if duration < 0:
        raise ValueError("Duration cannot be negative")
    if foodCost < 0:
        raise ValueError("Food cost cannot be negative")
    if not 0 <= discount <= 100:
        raise ValueError("Discount must be between 0 and 100")

    details = {
        "travellerName": travellerName,
        "equipment": list(equipment),
        **settings,
    }
    totalFoodCost = duration * foodCost * (1 - discount / 100)
    return details, totalFoodCost, len(equipment)


# Calculate a power by repeatedly multiplying with a recursive call.
def calculatePower(base, exponent):
    if not isinstance(exponent, int):
        raise TypeError("Exponent must be an integer")
    if exponent < 0:
        raise ValueError("Exponent cannot be negative")
    if exponent == 0:
        return 1
    return base * calculatePower(base, exponent - 1)


def recursiveTreasureSum(values, multiplier=1):
    if not values:
        return 0
    total = values[0] + recursiveTreasureSum(values[1:], 1)
    return total * multiplier


# Yield qualifying crystal values one at a time.
def crystalSequence(count, start=1, step=2, condition=None):
    if not isinstance(count, int):
        raise TypeError("Count must be an integer")
    if count < 0:
        raise ValueError("Count cannot be negative")
    if step == 0:
        raise ValueError("Step cannot be zero")

    produced = 0
    value = start
    while produced < count:
        if condition is None or condition(value):
            yield value
            produced += 1
        value += step


def countTreasureDigits(value):
    value = abs(int(value))
    if value < 10:
        return 1
    return 1 + countTreasureDigits(value // 10)


# Filter, adjust, sort, and report processed treasure values.
def treasureVault(
    treasures, minimum=0, tax=0, multiplier=1, descending=False, condition=None
):
    if not 0 <= tax <= 100:
        raise ValueError("Tax must be between 0 and 100")
    if multiplier < 0:
        raise ValueError("Multiplier cannot be negative")

    processed = []
    for value in treasures:
        if value < minimum:
            continue
        if condition is not None and not condition(value):
            continue
        processedValue = value * multiplier * (1 - tax / 100)
        processed.append(processedValue)

    processed.sort(reverse=descending)
    total = sum(processed)
    count = len(processed)
    average = total / count if count else 0
    highest = max(processed) if processed else None
    digitCount = sum(countTreasureDigits(value) for value in processed)
    return processed, total, count, average, highest, digitCount


def main():
    while True:
        print("\nLost Kingdom Treasure Hunt")
        print("1. Create password")
        print("2. Calculate treasure")
        print("3. Analyse gold")
        print("4. Sort treasures")
        print("5. Prepare expedition")
        print("6. Calculate power")
        print("7. Crystal sequence")
        print("8. Treasure vault")
        print("0. Exit")

        choice = input("Choose 0-8: ").strip()
        match choice:
            case "1":
                name = input("Enter traveller name: ").strip()
                print(createPassword(name))
            case "2":
                print(calculateTreasure(10, 20, 30))
            case "3":
                print(analyseGold(10, 20, 30))
            case "4":
                print(sorted(treasures, key=lambda record: record[0]))
                print(sorted(treasures, key=lambda record: record[1], reverse=True))
            case "5":
                print(prepareExpedition("Alex", "Sword", "Map", destination="Forest"))
            case "6":
                print(calculatePower(2, 5))
            case "7":
                print(list(crystalSequence(5)))
            case "8":
                print(treasureVault([10, 20, 30]))
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()
