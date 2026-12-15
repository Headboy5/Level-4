# CityBikeGo Summary Report

Sets were appropriate for customer analysis because a set automatically removes duplicate names and supports union, intersection, and difference operations for regular, new, and inactive customer classification. Tuples were suitable for immutable booking records because each booking has a fixed customer, station, day type, and duration structure. Dictionaries efficiently aggregated station bookings, station customer sets, cycling hours, and ride counts. Conversions between lists and sets removed duplicates and enabled sorted reporting; dictionary keys, values, items, copies, and temporary structures made the data easier to inspect and safely demonstrate dictionary operations.

The main limitation is that the supplied data is a small sample rather than a full monthly dataset. A production version would read persistent booking data, validate fields, and account for repeated bookings by the same customer on the same day.
