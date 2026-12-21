# 🔐 Password Strength Checker using Python

## 📌 About the Project

The **Password Strength Checker** is a beginner-friendly Python project that checks whether a password is Strong, Medium, or Weak based on five security conditions.

The program analyzes the password and provides suggestions to improve its strength if any security requirements are missing.

## 🎯 Objectives

- Check the length of a password.
- Identify uppercase and lowercase letters.
- Check whether numbers are included.
- Detect special characters.
- Calculate password strength using a scoring system.
- Display suggestions to improve weak passwords.

## ✨ Features

- **Length Checking:** Checks whether the password contains at least 8 characters.
- **Uppercase Checking:** Detects capital letters (A-Z).
- **Lowercase Checking:** Detects small letters (a-z).
- **Number Checking:** Checks for digits (0-9).
- **Special Character Checking:** Detects symbols such as @, #, $, and %.
- **Strength Score:** Calculates a score out of 5.
- **Improvement Suggestions:** Displays messages explaining how to improve a weak password.

## 🛠️ Technologies Used

- Python 3
- String Operations
- Conditional Statements (if-else)
- Loops
- Built-in Functions

## 📂 Project Structure

```text
CodeOrbit_Password-strength-checker/
│
├── password.py
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/demo101-lab/CodeOrbit_Password-strength-checker.git
```

### Step 2: Open the Project Folder

```bash
cd CodeOrbit_Password-strength-checker
```

### Step 3: Run the Python Program

```bash
python password.py
```

## 💻 Sample Input and Output

### Example 1: Strong Password

**Input:**
```text
Enter your password: Hello@123
```

**Output:**
```text
Password Strength:
Strong Password!
Score: 5 / 5
```

### Example 2: Medium Password

**Input:**
```text
Enter your password: hello123
```

**Output:**
```text
Improve: Add an uppercase letter (A-Z).
Improve: Add a special character (@, #, $).

Password Strength:
Medium Password!
Score: 3 / 5
```

### Example 3: Weak Password

**Input:**
```text
Enter your password: hello
```

**Output:**
```text
Improve: Use at least 8 characters.
Improve: Add an uppercase letter (A-Z).
Improve: Add a number (0-9).
Improve: Add a special character (@, #, $).

Password Strength:
Weak Password!
Score: 1 / 5
```

## 📊 Password Checking Criteria

| Criteria | Requirement |
|---|---|
| Length | Minimum 8 characters |
| Uppercase | At least one capital letter |
| Lowercase | At least one small letter |
| Numbers | At least one digit |
| Special Characters | At least one symbol |

## 📈 Password Strength Levels

| Score | Password Strength |
|---|---|
| 5/5 | Strong |
| 3–4/5 | Medium |
| 0–2/5 | Weak |

## 📚 Python Concepts Used

- `input()` – Takes password input from the user.
- `len()` – Counts the number of characters.
- `if-else` – Checks password conditions.
- `any()` – Checks whether at least one character satisfies a condition.
- `isupper()` – Checks uppercase letters.
- `islower()` – Checks lowercase letters.
- `isdigit()` – Checks numeric digits.
- `isalnum()` – Identifies special characters using character checks.
- `score += 1` – Increases the password strength score.

## 🔮 Future Improvements

- Add a graphical user interface (GUI).
- Add password generation functionality.
- Detect commonly used passwords.
- Improve password security analysis.
- Add more advanced password validation rules.

## ⚠️ Disclaimer

This project is developed for educational purposes. It checks basic password composition rules and does not guarantee protection against password guessing, reuse, or data breaches.

## 👨‍💻 Author

Created as a beginner-friendly Python project to practice programming fundamentals.

---

⭐ If you find this project useful, consider giving this repository a star!
