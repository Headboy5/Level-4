# COM4103 Week 10: simulated hospital PII protection prototype.
# This script intentionally contains no user-defined functions or classes.

# Store fixed staff login details, identities, roles, and departments.
staffDatabase = {
    "drSmith": {
        "password": "Cardiology123",
        "identity": "drSmith@hospital.nhs",
        "role": "doctor",
        "department": "cardiology",
    },
    "nurseJones": {
        "password": "Radiology123",
        "identity": "nurseJones@hospital.nhs",
        "role": "nurse",
        "department": "radiology",
    },
    "adminLee": {
        "password": "Admin123",
        "identity": "adminLee@hospital.nhs",
        "role": "admin",
        "department": "reception",
    },
}

# Track login status and the number of remaining attempts.
loggedIn = False
attemptsLeft = 3

# Staff authentication
while attemptsLeft > 0 and not loggedIn:
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username in staffDatabase and staffDatabase[username]["password"] == password:
        loggedIn = True
        staffIdentity = staffDatabase[username]["identity"]
        staffRole = staffDatabase[username]["role"]
        staffDepartment = staffDatabase[username]["department"]
        print("Login successful.")
    else:
        attemptsLeft -= 1
        if attemptsLeft > 0:
            print(f"Invalid login. {attemptsLeft} attempt(s) remaining.")
        else:
            print("Too many failed attempts. System exiting.")

# Store patient data and the information needed for identity and integrity checks.
if loggedIn:
    patientPII = ""
    encryptedPII = ""
    decryptedPII = ""
    encryptingIdentity = ""
    storedSignature = None

    # Main hospital menu
    while True:
        print("\nHospital PII Security System")
        print("1: Enter or update patient details")
        print("2: Encrypt patient data")
        print("3: Decrypt patient data")
        print("4: Convert patient data")
        print("5: Show staff identity and permissions")
        print("6: Exit system")

        choice = input("Choose 1-6: ").strip()

        match choice:
            case "1":
                # Collect or update the patient's PII.
                if staffRole not in ("doctor", "nurse", "admin"):
                    print("Access denied: your role cannot enter patient data.")
                else:
                    fullName = input("Full name: ").strip()
                    dateOfBirth = input("Date of birth (YYYY-MM-DD): ").strip()
                    placeOfBirth = input("Place of birth: ").strip()
                    countryOfBirth = input("Country of birth: ").strip()
                    homeAddress = input("Full address: ").strip()

                    patientPII = (
                        f"Name: {fullName}|DOB: {dateOfBirth}|"
                        f"Place of birth: {placeOfBirth}|Country of birth: {countryOfBirth}|"
                        f"Address: {homeAddress}"
                    )
                    encryptedPII = ""
                    decryptedPII = ""
                    encryptingIdentity = ""
                    storedSignature = None
                    print("Patient PII stored in memory.")

            case "2":
                # Encrypt the PII and store its linked identity and signature.
                if patientPII == "":
                    print("Enter patient details first.")
                elif staffRole not in ("doctor", "nurse", "admin"):
                    print("Access denied: you cannot encrypt patient data.")
                else:
                    encryptedPII = ""
                    shift = 3
                    for character in patientPII:
                        encryptedPII += chr(ord(character) + shift)

                    storedSignature = sum(ord(character) for character in encryptedPII)
                    encryptingIdentity = staffIdentity
                    decryptedPII = ""
                    print("Patient PII encrypted with a Caesar cipher shift of 3.")
                    print("Encrypted data is linked to:", encryptingIdentity)

            case "3":
                # Check identity, role, department, and data integrity before decryption.
                if encryptedPII == "":
                    print("No encrypted patient data is available.")
                elif staffIdentity != encryptingIdentity:
                    print(
                        "Identity check failed: only the staff identity that encrypted the record may decrypt it."
                    )
                elif staffRole not in ("doctor", "nurse"):
                    print(
                        "Attribute-based access denied: your role cannot view patient PII."
                    )
                elif staffDepartment not in ("cardiology", "radiology"):
                    print(
                        "Attribute-based access denied: your department cannot decrypt patient PII."
                    )
                else:
                    tamperChoice = (
                        input(
                            "Simulate tampering by changing the encrypted record? (y/n): "
                        )
                        .strip()
                        .lower()
                    )
                    if tamperChoice == "y":
                        encryptedPII += "!"
                        print("Encrypted record changed for testing.")

                    currentSignature = sum(ord(character) for character in encryptedPII)
                    if currentSignature != storedSignature:
                        print("Warning: patient record may have been altered.")
                    else:
                        print(
                            "Data integrity check passed: patient record appears unchanged."
                        )
                        decryptedPII = ""
                        for character in encryptedPII:
                            decryptedPII += chr(ord(character) - 3)
                        print("Decrypted PII:", decryptedPII)

            case "4":
                # Convert the selected PII text into a chosen number format.
                if patientPII == "" and encryptedPII == "":
                    print("No patient data is available to convert.")
                elif staffRole != "admin":
                    print(
                        "Access denied: only admin staff can perform number-format conversions."
                    )
                else:
                    print("Convert: 1 = encrypted PII, 2 = decrypted/plain PII")
                    dataChoice = input("Choose 1 or 2: ").strip()
                    if dataChoice == "1":
                        selectedText = encryptedPII
                    elif dataChoice == "2":
                        selectedText = patientPII
                    else:
                        selectedText = ""

                    if selectedText == "":
                        print("No data is available for that choice.")
                    else:
                        print("Format: 1=binary, 2=decimal, 3=octal, 4=hexadecimal")
                        formatChoice = input("Choose 1-4: ").strip()
                        for character in selectedText:
                            decimalValue = ord(character)
                            match formatChoice:
                                case "1":
                                    print(bin(decimalValue), end=" ")
                                case "2":
                                    print(decimalValue, end=" ")
                                case "3":
                                    print(oct(decimalValue), end=" ")
                                case "4":
                                    print(hex(decimalValue), end=" ")
                                case _:
                                    print("Invalid format choice.")
                                    break
                        print()

            case "5":
                # Show the current staff identity and available permissions.
                print("Identity:", staffIdentity)
                print("Role:", staffRole)
                print("Department:", staffDepartment)
                if staffRole in ("doctor", "nurse"):
                    print("Permissions: enter data, encrypt, decrypt patient PII")
                elif staffRole == "admin":
                    print(
                        "Permissions: enter data, encrypt, number-format conversions, audit identity"
                    )
                else:
                    print("Permissions: none")

            case "6":
                print("System exiting.")
                break

            case _:
                print("Invalid menu choice.")
