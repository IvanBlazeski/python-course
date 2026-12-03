name = input("Name: ")
password = input("Password: ")

score = 0
missing = []

if len(password) >= 12:
    score += 1
else:
    missing.append("at least 12 characters")
if any(c.islower() for c in password):
    score += 1
else:
    missing.append("a lowercase letter")
if any(c.isupper() for c in password):
    score += 1
else:
    missing.append("an uppercase letter")
if any(c.isdigit() for c in password):
    score += 1
else:
    missing.append("a digit")
if any(not c.isalnum() for c in password):
    score += 1
else:
    missing.append("a symbol")

common = ["password", "123456", "12345678", "qwerty", "letmein", "admin"]

if password.lower() in common:
    score = 0
    missing = ["not a common password"]
elif name and name.lower() in password.lower():
    score = 0
    missing = ["must not contain your name"]

if score <= 2:
    label = "weak"
elif score <= 4:
    label = "ok"
else:
    label = "strong"

print(f"Score: {score}/5 ({label})")
if missing:
    print(f"Missing: {', '.join(missing)}")