import re

# List of common weak passwords
COMMON_PASSWORDS = [
    "password",
    "123456",
    "123456789",
    "qwerty",
    "admin",
    "welcome",
    "abc123",
    "letmein"
]


def analyze_password(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check digit
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Check special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Check common password
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This is a common password. Choose a unique password.")
    else:
        score += 2

    # Determine password strength
    if score <= 3:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, feedback