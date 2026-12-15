# Week 9: CityBikeGo data analytics using sets, tuples, and dictionaries.

customerListMonthOne = ["Ali", "Ben", "Ali", "Dana", "Cara", "Ben"]
customerListMonthTwo = ["Ali", "Ella", "Ben", "Frank", "Cara", "Ben"]

bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2),
]
loyalCustomers = {"Ali", "Cara"}

monthOneSet = set(customerListMonthOne)
monthTwoSet = set(customerListMonthTwo)

regularCustomers = monthOneSet & monthTwoSet
newCustomers = monthTwoSet - monthOneSet
inactiveCustomers = monthOneSet - monthTwoSet
allCustomers = monthOneSet | monthTwoSet

stationBookings = {}
stationCustomers = {}
customerHours = {}
customerRideCounts = {}

for customerId, stationName, dayType, durationHours in bookingData:
    stationBookings[stationName] = stationBookings.setdefault(stationName, 0) + 1
    customerSet = stationCustomers.setdefault(stationName, set())
    customerSet.add(customerId)

    customerHours[customerId] = customerHours.get(customerId, 0) + durationHours
    customerRideCounts[customerId] = customerRideCounts.get(customerId, 0) + 1

mostActiveStation = max(stationBookings, key=stationBookings.get)
loyalInBookings = loyalCustomers & set(customerRideCounts.keys())

# Demonstrate required dictionary methods on separate temporary structures.
temporaryCustomers = customerRideCounts.copy()
initialCounts = dict.fromkeys(allCustomers, 0)
initialCounts.update(customerRideCounts)
removedCustomer = temporaryCustomers.pop("Ella")
removedPair = temporaryCustomers.popitem()
temporaryCustomerKeys = list(initialCounts.keys())
temporaryCustomerValues = list(initialCounts.values())
temporaryCustomerItems = list(initialCounts.items())
temporaryCustomers.clear()

print("CityBikeGo Monthly Summary")
print("==========================")
print("Unique customers:", len(allCustomers))
print("All customers:", sorted(allCustomers))
print("Regular customers:", sorted(regularCustomers))
print("New customers:", sorted(newCustomers))
print("Inactive customers:", sorted(inactiveCustomers))
print()
print("Station activity:")
for stationName in sorted(stationBookings):
    print(f"{stationName}: {stationBookings[stationName]} bookings, {len(stationCustomers[stationName])} unique customers")
print("Most active station:", mostActiveStation)
print()
print("Customer cycling hours:")
for customerId in sorted(customerHours):
    print(f"{customerId}: {customerHours[customerId]} hours, {customerRideCounts[customerId]} rides")
print("Loyal customers in bookings:", sorted(loyalInBookings))
print("Set/tuple/dictionary conversions demonstrated:", isinstance(tuple(allCustomers), tuple), isinstance(list(monthOneSet), list), isinstance(dict(stationBookings), dict))
