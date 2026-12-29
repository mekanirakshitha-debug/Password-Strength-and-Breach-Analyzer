common_passwords = ["123456","password","12345678","qwerty","india123","admin"]
password = input("Enter your password:")
upper = 0
lower = 0
digit = 0
special = 0

for ch in password:
    if ch.isupper():
        upper = upper + 1
    elif ch.islower():
        lower = lower + 1
    elif ch.isdigit():
        digit = digit + 1
    else:
        special = special + 1

score = 0
print("\n--- Password Analysis Report ---")
if len(password) >=8:
    score = score + 1
else:
    print("-Make password at least 8 characters long.")
if upper > 0:
    score = score + 1
else:
    print("- Add at least one uppercase letter (A-Z).")
if lower > 0:
    score = score + 1
else:
    print("- Add at least one lowercase letter (a-z).")
if digit > 0:
    score = score + 1
else: print("- Add at least one number (0-9).")
if special > 0:
    score = score + 1
else:
    print("- Add at least one special character (@, #, $, !).")
#Common Breach Check & Final Strength
if password.lower() in common_passwords:
    print("\nStatus: HIGH RISK! This is a common leaked password.")
    print("Security Score: 0 / 5")
else:
    print(f"\nSecurity Score: {score} / 5")
    if score <= 2:
        print("Status: WEAK Password")
    elif score <= 4:
        print("Status: MODERATE Password")
    else:
        print("Status: STRONG password")       