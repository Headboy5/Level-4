# Direct tests for every required Week 7 string helper.

from string_manipulation import *

assert StringManipulationReverse("python") == "nohtyp"
assert StringManipulationUpperLowerLowered("PYTHON") == "python"
assert StringManipulationTitleCase("the town") == "The Town Is Great"
assert StringManipulationSwapcase("PyThOn") == "pYtHoN"
assert StringManipulationStrip("  hello  ") == "hello"
assert StringManipulationLstrip("---hello") == "hello"
assert StringManipulationCentre("book") == "--------book--------"
assert StringManipulationStartsEnds("python", "py", "on") == ("yes", "yes")
assert StringManipulationFindIndex("banana", "ana") == (1, 1)
assert StringManipulationCount("banana", "a") == 3
assert StringManipulationSplitJoin("red,green,blue") == "red-green-blue"
assert StringManipulationSplitlinesJoin("one\ntwo") == "one;two"
assert StringManipulationZfill("42") == "00042"
assert StringManipulationCharTests("Hello") == (True, False, True, False, False, False, True)
assert clean("  Python ") == "python"

print("All Week 7 helper tests passed.")
