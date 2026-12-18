# Code Readability and Maintainability

A program is readable when another person can understand its purpose and follow the strucure of the code. A program is maintainable when you can make a change without introducing faults or repeatedly rewriting the logic. PEP 8 (Python Enhancement Proposal 8) gives particular attention to consistency and clear layout because Python code is usually "read more often than it is written" (van Rossum, Warsaw and Coghlan, 2001).

Descriptive names explain much of the code before it is examined. In Week 9, `customerHours` and `stationBookings` show whether a value represents customer cycling hours or station bookings. In Week 6, `libraryBooks` identifies the list of titles, while `searchBook` and `removeBookAt` describe operations on it. The Week 10 names `storedSignature`, `encryptingIdentity`, and `staffDepartment` also identify the purpose of their values. CamelCase is used for variables and functions, while capital letters identify fixed values such as `WORDS` in Week 7. Martin (2009) argues that names should reveal intent.

Dividing work into functions keeps menu choices separate from the operations they perform. Week 6 has separate functions for adding, searching, removing, sorting, copying, and restoring books. A sorting change can therefore be made in `sortBooks` instead of at every menu location. Week 9 uses the same arrangement. `displayFullReport` calls `displayCustomerReport` and `displayStationReport`, so a change to one report does not require the other to be rewritten.

Comments explain sections that names or simple statements cannot make clear. Week 4 comments identify the worksheet exercise performed by each function. Week 10 comments mark login, PII entry, encryption, access, integrity, conversion, and menu stages because the worksheet does not permit functions or classes. The comments describe purpose rather than repeat the line below, and PEP 8 discourages comments that add no information (van Rossum, Warsaw and Coghlan, 2001).

Input validation makes faults easier to identify. Week 4 rejects zero or non-numeric list sizes and repeats the question. Week 5 accepts assessment marks only between 0 and 100, while Week 6 checks indices before insertion or removal. In Week 8, a negative exponent or zero generator step raises a `ValueError` with a specific message. Keeping validation close to the input prevents invalid values from reaching later operations.

Testing separates expected behaviour from implementation. Automated assertions checked calculated results and function behaviour across normal and boundary values. Interactive menu runs also exercised invalid choices and state-dependent paths. A zero list size, an index outside the available range, a negative exponent, a zero generator step, and repeated failed logins can expose faults that ordinary inputs do not reach. A failed test identifies a specific result that differs from the expected behaviour, so later changes can be checked against existing requirements.

Documentation provides information that source code alone cannot give. A README explains how the programmes should be run, while comments explain the purpose of particular sections. Test records show which inputs were checked and what output was expected. Documentation therefore needs to remain consistent with the code: a change to a menu, result, or validation rule may also require changes to the instructions and evidence.

## References

Martin, R. C. (2009) *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall.

van Rossum, G., Warsaw, B., and Coghlan, A. (2001) *PEP 8: Style Guide for Python Code*. Python Software Foundation. Available at: https://peps.python.org/pep-0008/ (Accessed: 18 December 2026).
