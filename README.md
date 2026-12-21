# 🔐 Password Strength Checker

## 📌 About the Project
The Password Strength Checker is a simple Python project that checks whether a password is Strong, Medium, or Weak based on different security conditions.

It checks password length, uppercase letters, lowercase letters, numbers, and special characters. It also provides suggestions to help users improve weak passwords.

## 🎯 Features
- Checks password length (minimum 8 characters).
- Detects uppercase letters (A-Z).
- Detects lowercase letters (a-z).
- Checks numbers (0-9).
- Checks special characters (@, #, $, etc.).
- Calculates a password strength score out of 5.
- Displays improvement suggestions for weak passwords.

## 🛠️ Technologies Used
- Python 3
- Basic String Operations
- Conditional Statements (if-else)
- Loops
- Built-in Python Functions

## 📂 Project Structure

```text
Password-Strength-Checker/
│
├── password_checker.py
└── README.md
```

## 🚀 How to Run the Project

**Step 1:** Clone this repository.

```bash
git clone https://github.com/your-username/Password-Strength-Checker.git
```

**Step 2:** Open the project folder.

```bash
cd Password-Strength-Checker
```

**Step 3:** Run the Python program.

```bash
python password_checker.py
```

## 💻 Sample Output

```text
Enter your password: Hello@123

Password Strength:
Strong Password!
Score: 5 / 5
```

### Example Password Results

| Password | Strength |
|---|---|
| hello | Weak |
| hello123 | Medium |
| Hello@123 | Strong |

## 📊 Password Checking Criteria

| Criteria | Requirement |
|---|---|
| Length | Minimum 8 characters |
| Uppercase | At least one capital letter |
| Lowercase | At least one small letter |
| Numbers | At least one digit |
| Special Characters | At least one symbol |

### Password Strength Levels

- **Strong:** Score = 5
- **Medium:** Score = 3 or 4
- **Weak:** Score = 0, 1 or 2

## 📚 What I Learned
Through this project, I learned:
- How to take user input using `input()`.
- How to use conditional statements.
- How to check string characters using `isupper()`, `islower()`, and `isdigit()`.
- How to use `any()` to check conditions.
- How to calculate scores using variables.
- How to build a basic Python project.

## 🔮 Future Improvements
- Add a graphical user interface (GUI).
- Check password strength using more advanced security rules.
- Detect commonly used and compromised passwords.
- Add password generation functionality.

## ⚠️ Disclaimer
This is a beginner-level educational project. It checks basic password composition rules and does not guarantee that a password is secure against guessing, reuse, or data breaches.

## 👨‍💻 Author
Created as a beginner Python project to practice programming fundamentals.

---

⭐ If you find this project useful, consider giving the repository a star!
