import citybikego_analysis as analysis

assert analysis.monthOneSet == {"Ali", "Ben", "Dana", "Cara"}
assert analysis.monthTwoSet == {"Ali", "Ella", "Ben", "Frank", "Cara"}
assert analysis.regularCustomers == {"Ali", "Ben", "Cara"}
assert analysis.newCustomers == {"Ella", "Frank"}
assert analysis.inactiveCustomers == {"Dana"}
assert analysis.mostActiveStation == "StationA"
assert analysis.customerHours["Ali"] == 5
assert analysis.customerRideCounts["Ella"] == 1
assert analysis.loyalInBookings == {"Ali", "Cara"}

print("Week 9 CityBikeGo tests passed.")
