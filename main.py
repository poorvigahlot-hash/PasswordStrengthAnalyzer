
from checker import analyze_password
from generator import generate_password
from database import is_reused, save_password

print("=" * 40)
print("      PASSWORD STRENGTH ANALYZER")
print("=" * 40)

password = input("Enter Password: ")

score, strength, feedback = analyze_password(password)

print("\nPassword Strength:", strength)
print("Score:", score)

if is_reused(password):
    print("\n⚠ Warning: This password has already been used.")
else:
    save_password(password)

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)

    print("\nSuggested Strong Password:")
    print(generate_password())
else:
    print("\nExcellent Password!")