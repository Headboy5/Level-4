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

monthOneSubset = monthOneSet.issubset(allCustomers)
monthTwoSuperset = monthTwoSet.issuperset(regularCustomers)
noSharedCustomers = monthOneSet.isdisjoint({"NotInMonthOne"})
bookingSet = set(bookingData)
bookingDictionary = {
    (customerId, stationName): (dayType, durationHours)
    for customerId, stationName, dayType, durationHours in bookingSet
}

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


def displayCustomerReport():
    print("CityBikeGo Customer Summary")
    print("Unique customers:", len(allCustomers))
    print("Regular customers:", sorted(regularCustomers))
    print("New customers:", sorted(newCustomers))
    print("Inactive customers:", sorted(inactiveCustomers))


def displayStationReport():
    print("CityBikeGo Station Summary")
    for stationName in sorted(stationBookings):
        print(
            f"{stationName}: {stationBookings[stationName]} bookings, {len(stationCustomers[stationName])} unique customers"
        )
    print("Most active station:", mostActiveStation)


def displayFullReport():
    print("CityBikeGo Monthly Summary")
    print("==========================")
    displayCustomerReport()
    print("Customer cycling hours:")
    for customerId in sorted(customerHours):
        print(
            f"{customerId}: {customerHours[customerId]} hours, {customerRideCounts[customerId]} rides"
        )
    displayStationReport()
    print("Loyal customers in bookings:", sorted(loyalInBookings))


def displayConversions():
    print(
        "Set relationship checks:", monthOneSubset, monthTwoSuperset, noSharedCustomers
    )
    print("Tuple count:", len(bookingSet))
    print("Dictionary entry count:", len(bookingDictionary))


def main():
    while True:
        print("\nCityBikeGo Data Analysis")
        print("1. Customer summary")
        print("2. Station summary")
        print("3. Full report")
        print("4. Set and structure conversions")
        print("0. Exit")

        choice = input("Choose 0-4: ").strip()
        match choice:
            case "1":
                displayCustomerReport()
            case "2":
                displayStationReport()
            case "3":
                displayFullReport()
            case "4":
                displayConversions()
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()
