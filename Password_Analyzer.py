import re

password = input("Enter a password: ")

score = 0
suggestions = []

if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters")

if re.search("[A-Z]", password):
    score += 1
else:
    suggestions.append("Add an uppercase letter")

if re.search("[a-z]", password):
    score += 1
else:
    suggestions.append("Add a lowercase letter")

if re.search("[0-9]", password):
    score += 1
else:
    suggestions.append("Add a number")

if re.search("[!@#$%^&*]", password):
    score += 1
else:
    suggestions.append("Add a special character")

if score <= 2:
    strength = "Weak Password"
elif score <= 4:
    strength = "Medium Password"
else:
    strength = "Strong Password"

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for item in suggestions:
        print("-", item)