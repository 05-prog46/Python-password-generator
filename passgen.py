import random
import string

print("=" * 40)
print("      PASSWORD GENERATOR")
print("=" * 40)

# Password length
while True:
    try:
        length = int(input("Enter password length (minimum 6): "))
        if length >= 6:
            break
        else:
            print("Password length must be at least 6.")
    except ValueError:
        print("Please enter a valid number.")

# Character choices
use_upper = input("Include uppercase letters? (y/n): ").lower() == "y"
use_lower = input("Include lowercase letters? (y/n): ").lower() == "y"
use_digits = input("Include numbers? (y/n): ").lower() == "y"
use_symbols = input("Include special characters? (y/n): ").lower() == "y"

characters = ""

if use_upper:
    characters += string.ascii_uppercase

if use_lower:
    characters += string.ascii_lowercase

if use_digits:
    characters += string.digits

if use_symbols:
    characters += string.punctuation

if characters == "":
    print("\nError: You must select at least one character type.")
else:
    password = "".join(random.choice(characters) for _ in range(length))

    print("\nGenerated Password:")
    print(password)

    # Password Strength
    if length >= 12 and use_upper and use_lower and use_digits and use_symbols:
        print("Strength: Strong 💪")
    elif length >= 8:
        print("Strength: Medium 👍")
    else:
        print("Strength: Weak ⚠️")