
password = input("Enter your password: ")

score = 0

# Check length
if len(password) >= 8:
    score += 1
else:
    print("Improve: Use at least 8 characters.")

# Check uppercase
if any(char.isupper() for char in password):
    score += 1
else:
    print("Improve: Add an uppercase letter (A-Z).")

# Check lowercase
if any(char.islower() for char in password):
    score += 1
else:
    print("Improve: Add a lowercase letter (a-z).")

# Check numbers
if any(char.isdigit() for char in password):
    score += 1
else:
    print("Improve: Add a number (0-9).")

# Check special characters
if any(not char.isalnum() for char in password):
    score += 1
else:
    print("Improve: Add a special character (@, #, $).")

# Display password strength
print("\nPassword Strength:")

if score == 5:
    print("Strong Password!")
elif score >= 3:
    print("Medium Password!")
else:
    print("Weak Password!")

print("Score:", score, "/ 5")
