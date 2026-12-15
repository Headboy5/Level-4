# Direct tests for the Week 8 Lost Kingdom challenges.

from lost_kingdom import *

assert createPassword("Alex", 42) == "ALEX-42"
assert createPassword("Mia") == "MIA-100"
assert createPassword("Alex", 42, "DRAGON") == "DRAGON-ALEX-42"

assert calculateTreasure(10, 20, 30) == 60
assert calculateTreasure(10, 20, 30, fee=5) == 55
assert calculateTreasure(10, 20, multiplier=2) == 60
assert calculateTreasure() == 0

assert analyseGold(10, 20, 30) == (60, 3, 30, 10, 20)
assert analyseGold() == (0, 0, None, None, 0)
assert analyseGold(10, 20, multiplier=2) == (60, 2, 40, 20, 30)

nameSorted = sorted(treasures, key=lambda record: record[0])
assert nameSorted[0][0] == "Diamond"
valueSorted = sorted(treasures, key=lambda record: record[1], reverse=True)
assert valueSorted[0][0] == "Diamond"
highValue = list(filter(lambda record: record[1] > 100, treasures))
assert len(highValue) == 3
nameTotals = [(record[0], record[1] * record[2]) for record in treasures]
assert ("Ruby", 360) in nameTotals
totalSorted = sorted(treasures, key=lambda record: (-record[1] * record[2], record[0]))
assert totalSorted[0][0] == "Pearl"

settings, cost, count = prepareExpedition("Alex", "Sword", "Map", duration=2, foodCost=10, discount=50, destination="Forest")
assert settings["destination"] == "Forest"
assert cost == 10
assert count == 2

assert calculatePower(2, 5) == 32
assert calculatePower(-3, 3) == -27
assert calculatePower(9, 0) == 1
assert recursiveTreasureSum([10, 20, -5]) == 25
assert recursiveTreasureSum([10, 20], 2) == 60

assert list(crystalSequence(3)) == [1, 3, 5]
assert list(crystalSequence(3, start=10, step=-2)) == [10, 8, 6]
assert list(crystalSequence(2, start=1, step=1, condition=lambda value: value % 2 == 0)) == [2, 4]

allVault = treasureVault([10, 20, 30])
assert allVault == ([10, 20, 30], 60, 3, 20, 30, 6)
partialVault = treasureVault([10, 20, 30], condition=lambda value: value >= 20)
assert partialVault[2] == 2
noneVault = treasureVault([-10, -20], minimum=0)
assert noneVault == ([], 0, 0, 0, None, 0)

print("Week 8 core tests passed.")
