import string

def check_password(password):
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
    return problems

while True:
    pw = input("Enter your password: ")
    problems = check_password(pw)
    if not problems:
        print("Password is valid")
        break
    print("Password has the following problems:")
    for problem in problems:
        print("-", problem)