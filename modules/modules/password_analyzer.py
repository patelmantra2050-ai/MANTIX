import string

def analyze_password():

    print("\n========== MANTIX PASSWORD ANALYZER ==========")

    password = input("Enter Password: ")

    if not password:
        print("Error: Password cannot be empty!")
        return

    score = 0
    checks = []

    if len(password) >= 12:
        score += 1
        checks.append("Good Length: PASS")
    else:
        checks.append("Good Length: FAIL")

    if any(c.isupper() for c in password):
        score += 1
        checks.append("Uppercase: PASS")
    else:
        checks.append("Uppercase: FAIL")

    if any(c.islower() for c in password):
        score += 1
        checks.append("Lowercase: PASS")
    else:
        checks.append("Lowercase: FAIL")

    if any(c.isdigit() for c in password):
        score += 1
        checks.append("Numbers: PASS")
    else:
        checks.append("Numbers: FAIL")

    if any(c in string.punctuation for c in password):
        score += 1
        checks.append("Special Characters: PASS")
    else:
        checks.append("Special Characters: FAIL")

    for item in checks:
        print(item)

    print("\nSecurity Score:", score, "/ 5")

    if score <= 2:
        print("Strength: WEAK")
    elif score <= 4:
        print("Strength: MEDIUM")
    else:
        print("Strength: STRONG")

    print("\nPassword Analysis Completed!")
