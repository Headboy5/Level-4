# COM4103 - Week 10 Lab

`patient_security_system.py` is a command-line prototype for secure hospital PII handling.

It demonstrates:

- Limited-attempt staff authentication
- Staff identity and role/department attributes
- Caesar cipher encryption and decryption with `ord()` and `chr()`
- Simulated identity-based and attribute-based access control
- A simple checksum digital-signature check
- Binary, decimal, octal, and hexadecimal character conversions
- A repeating menu controlled by loops and `if/elif` statements

The worksheet requires no user-defined functions or classes, so the script follows that constraint.

## Test accounts

- Doctor: `drSmith` / `Cardiology123`
- Nurse: `nurseJones` / `Radiology123`
- Admin: `adminLee` / `Admin123`

Test valid login, three invalid login attempts, PII entry, encryption, identity decryption, role restrictions, and number conversions.
