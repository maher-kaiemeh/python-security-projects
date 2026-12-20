import string

def load_common_passwords(filename):
    common = set()
    with open(filename) as file:
        for line in file:
            common.add(line.strip().lower())
        return common

def check_password(password, common_passwords):
    problems = []
    if len(password) < 12:
        problems.append("Password too short")
    if not any(char.isdigit() for char in password):
        problems.append("Password must contain at least one digit")
    if not any(char.isupper() for char in password):
        problems.append("Password must contain an uppercase letter")
    if not any(char.islower() for char in password):
        problems.append("Password must contain a lowercase letter")
    if not any(char in string.punctuation for char in password):
        problems.append("Password must contain a special character")
    if password.lower() in common_passwords:
        problems.append("Password is too common - choose something less predictable")
    return problems

try:
    common_passwords = load_common_passwords("common_passwords.txt")
except FileNotFoundError:
    print("Warning: common password list not found, skipping that check.")
    common_passwords = set()

while True:
    pw = input("Enter your password: ")
    problems = check_password(pw, common_passwords)
    if not problems:
        print("Password is valid")
        break
    print("Password has the following problems:")
    for problem in problems:
        print("-", problem)