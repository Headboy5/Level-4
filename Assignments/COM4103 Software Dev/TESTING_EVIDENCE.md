# Testing Evidence

I tested the programs on 18 December 2026. I checked syntax, normal input, invalid input, boundaries, and the main menu flows.

## Primary evidence: actual test results

The exact console outputs and pass/fail results are documented in [TEST_RESULTS.md](TEST_RESULTS.md). This document records actual script output for Weeks 4–10, including the Week 4 text-circle result, and does not rely on screenshots.

## Syntax check

Command:

`python -m compileall -q COM4103_SoftwareDevelopment_Portfolio`

Result: all seven submitted Python files compiled successfully with no syntax errors.

## Automated assertions

I ran a temporary test script outside the submission folder with 31 assertions across Weeks 4, 6, 7, 8, and 9. The result was:

`PASS: 31 portfolio assertions across Weeks 4, 6, 7, 8, and 9`

The checks included:

- The Week 4 worksheet list returned a total of 116. Empty plus-minus input raised `ValueError`, and invalid list sizes or values were reprompted.
- Week 6 backup and restore preserved the original library, duplicate copies were counted, partial search matched `python`, and index 99 was rejected.
- Week 7 passed reverse, lower, title, swapcase, prefix/suffix, find/index, count, join, split-lines, and zfill checks.
- Week 8 passed password, treasure, gold analysis, power, recursive sum, generator, and vault checks. Negative exponents and a zero generator step were rejected.
- Week 9 identified Ali, Ben, and Cara as regular customers; Ella and Frank as new customers; Dana as inactive; Ali's cycling total as five hours; and StationA as busiest. Set subset, superset, and disjoint checks also passed.

## Week 4 boundary test

Input: list size `abc`, list size `0`, then list size `3`, followed by `abc` as a list value.

Result:

- Both invalid list-size entries were rejected.
- The program allowed a later valid list size.
- Invalid list values are reprompted instead of crashing.

## Week 5 - both worksheet versions

The larger Week 5 worksheet covers loops, password validation, nested shapes, a number grid, practice tasks, and the advanced calendar. The separate “Worksheet 0” document covers functions. The single Week 5 deliverable includes both: menu options 1–5 cover the larger worksheet, and menu option 6 covers basic functions, parameters, returns, defaults, keyword arguments, `*args`, conversions, and the student grade calculator.

## Week 5 password test

Input: a wrong password, then `password123`.

Result:

- The wrong password left two attempts.
- The correct password printed `You have successfully logged on.`
## Week 5 functions test

Input: menu option `6`, student `Alice`, and assessment marks `65`, `72`, `81`.

Result:

- The default and keyword argument examples ran correctly.
- Conversion and calculation examples printed the expected results.
- The final report showed an average of `72.7` and `Result: PASS`.
## Week 5 practice test

Input: age `18`, random target `18` (using seed 1), then `0` to exit.

Result: the age was identified as adult, the guess was accepted, 12 and all times-tables were displayed, and the top-level menu returned to exit successfully.

## Week 10 login lockout test

Input: three pairs of invalid username and password values.

Result:

- First failure: two attempts remaining.
- Second failure: one attempt remaining.
- Third failure: `Too many failed attempts. System exiting.`

## Week 10 unchanged PII test

Input: `drSmith`, `Cardiology123`, a complete patient record, and options 2 and 3.

Result:

- Login was successful.
- The PII was encrypted and linked to `drSmith@hospital.nhs`.
- The integrity check passed.
- The record was decrypted and displayed.

## Week 10 tamper test

Input: the same doctor login and PII flow, followed by `y` when asked to simulate tampering.

Result:

- `Encrypted record changed for testing.` was printed.
- `Warning: patient record may have been altered.` was printed.
- The altered record was not accepted as unchanged.
## Exhaustive menu test

Every top-level menu option was tested across the seven Python files. Week 4 options 1–9 and exit; Week 5 options 1–6 and exit; Week 6 options 1–17 and exit; Week 7 options 1–3 and exit; Week 8 options 1–8 and exit; Week 9 options 1–4 and exit; and Week 10 login, PII, encryption, decryption, conversion, identity, tamper, lockout, and exit paths were run.

The matrix produced 20 passing process runs. I also checked invalid choices and invalid inputs. The earlier failure in this process came from my test input being sent to the wrong prompt, not from a Python exception in the submitted program.

## Formatting and control-flow check

The menu-based files use a loop, an exit option, and `match/case` where allowed. The Week 10 PII file keeps to the worksheet rule of not using user-defined functions or classes.

## Screenshot Evidence (supplementary)

The following PNG images are supplementary evidence in addition to the actual outputs in [TEST_RESULTS.md](TEST_RESULTS.md):

- [Week 4 boundaries](screenshots/week4_boundaries.png)
- [Week 4 exercises: list total, validation, plus-minus, and circle](screenshots/week4_exercises.png)
- [Week 5 combined worksheet evidence](screenshots/week5_combined.png)
- [Week 6 library operations](screenshots/week6_library.png)
- [Week 7 string stage](screenshots/week7_strings.png)
- [Week 8 treasure vault](screenshots/week8_functions.png)
- [Week 9 CityBikeGo report](screenshots/week9_citybikego.png)
- [Week 10 login lockout](screenshots/week10_login_lockout.png)
- [Week 10 PII and tamper check](screenshots/week10_pii_and_tamper.png)

I captured these images from actual program output. They show the result of the tests listed above.
## Limitation

The Week 10 techniques are portfolio prototypes. The Caesar cipher, fixed credentials, and checksum are not suitable for real hospital records. I have kept this limitation clear because the program is not a secure production system.
