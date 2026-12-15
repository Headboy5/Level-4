# Code Readability and Maintainability

I have found that readable code is important for more than making a program look neat. Other people must be able to test, change, and understand it later. This matters in my portfolio because the programs include menus, calculations, data analysis, and a patient information prototype. When names are unclear or logic is repeated, even a small change can cause an error. Readable code makes the purpose of a section clear, which also makes it easier to maintain (Martin and Martin, 2009).

I used descriptive names throughout the programs. For example, `customerHours`, `stationBookings`, and `libraryBooks` explain what they hold. In the Week 10 program, `storedSignature`, `encryptingIdentity`, and `staffDepartment` identify values used for access and integrity checks. Names such as `calculateTreasure`, `searchBook`, and `removeBookAt` also show what a function does. These names follow the general layout and naming advice in PEP 8 (Python Software Foundation, 2025). They are easier to follow than names such as `data` or `x`, particularly when an error appears.

The structure of the programs also helps with maintenance. In Week 6, adding, searching, removing, sorting, copying, and restoring books are separate functions. The menu calls those functions instead of repeating their logic. The Week 8 Lost Kingdom functions are also divided by responsibility, such as analysing coins or producing crystal values. This made it easier for me to test individual parts and find faults.

I used comments mainly where a reader might otherwise need to inspect several lines to understand the purpose. The Week 9 comments explain the use of sets and dictionaries. The Week 10 comments separate login, PII entry, encryption, access checks, signatures, conversions, and the menu. A short comment is useful here, while comments that repeat a straightforward line would add little information.

Input checks are part of both readability and reliability. Week 10 stops after three failed logins, while the Week 5 and Week 8 programs reject text or values outside the required ranges. Clear error messages tell the user what went wrong. This is easier to understand than a program that stops with an unexpected exception.

I used tests to check that changes did not break the working code. Assertions were used for the Week 7 string functions and Week 8 Lost Kingdom functions. I also checked the Week 9 customer categories and station totals. Interactive tests covered login attempts, invalid menu choices, passwords, and backup restoration. Automated checks are useful for repeated tests, but manual runs showed the program from a user's point of view.

The Week 10 work has important limitations. The Caesar cipher, checksum, and fixed usernames are classroom examples, not secure hospital controls. The role and department rules demonstrate attribute-based access, but they should not be treated as a real system. OWASP guidance recommends stronger, established security controls for authentication, encryption, and sensitive data (OWASP Foundation, 2024). This limitation should remain clear in the portfolio.

For me, maintainable code means that names make sense, repeated work is moved into functions, validation is clear, and tests support later changes. It also means acknowledging which parts are prototypes. These choices make the programs easier to understand and safer to develop further.

## References

Martin, R. C., and Martin, M. (2009) *Clean Code: A Handbook of Agile Software Craftsmanship*. Upper Saddle River, NJ: Prentice Hall.

OWASP Foundation (2024) *OWASP Top 10:2021*. Available at: https://owasp.org/Top10/ (Accessed: 13 December 2026).

Python Software Foundation (2025) *PEP 8 – Style Guide for Python Code*. Available at: https://peps.python.org/pep-0008/ (Accessed: 13 December 2026).
