# Week 8: Lost Kingdom treasure hunt functions.

def createPassword(travellerName, secretNumber=100, kingdomName=None):
    password = f"{travellerName.upper()}-{secretNumber}"
    if kingdomName:
        password = f"{kingdomName.upper()}-{password}"
    return password


def calculateTreasure(*treasureValues, fee=0, multiplier=1):
    return sum(treasureValues) * multiplier - fee


def analyseGold(*coinValues, multiplier=1):
    multiplied = tuple(value * multiplier for value in coinValues)
    if not multiplied:
        return 0, 0, None, None, 0
    total = sum(multiplied)
    count = len(multiplied)
    return total, count, max(multiplied), min(multiplied), total / count


treasures = [
    ("Ruby", 120, 3),
    ("Emerald", 80, 5),
    ("Diamond", 300, 1),
    ("Sapphire", 150, 2),
    ("Pearl", 60, 8),
]


def prepareExpedition(travellerName, *equipment, duration=1, foodCost=10, discount=0, **settings):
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


def treasureVault(treasures, minimum=0, tax=0, multiplier=1, descending=False, condition=None):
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
