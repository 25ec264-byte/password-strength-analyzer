
import re

common_passwords = [
    "password", "12345678", "qwerty",
    "admin", "123456789", "password123"
]

password = input("Enter your password: ")
score = 0
suggestions = []

# 1. Check length
if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters")

# 2. Check uppercase
if re.search(r"[A-Z]", password):
    score += 1
else:
    suggestions.append("Add uppercase letters")

# 3. Check lowercase
if re.search(r"[a-z]", password):
    score += 1
else:
    suggestions.append("Add lowercase letters")

# 4. Check numbers
if re.search(r"[0-9]", password):
    score += 1
else:
    suggestions.append("Add numbers")

# 5. Check special characters
if re.search(r"[^A-Za-z0-9]", password):
    score += 1
else:
    suggestions.append("Add special characters")

# 6. Check uniqueness
if (password.lower() not in common_passwords
        and len(set(password)) > 1):
    score += 1
else:
    suggestions.append("Avoid common or repeated passwords")

# Password strength
print("\nPassword Analysis:")

if password.lower() in common_passwords or len(set(password)) == 1:
    print("Strength: Weak")
elif score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

# Suggestions
print("\nSuggestions:")

if suggestions:
    for item in suggestions:
        print("-", item)
else:
    print("Your password is strong!")
