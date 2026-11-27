print("=" * 60)
print("                 PASSWORD VALIDATION REPORT")
print("=" * 60)

# 1. Take input from the user
username = input("Enter your username: ")
password = input("Enter your password: ")

# 2. Validate the password against rules
has_min_length = len(password) >= 8
has_digit = any(ch.isdigit() for ch in password)
has_upper = any(ch.isupper() for ch in password)

length_status = "[PASS]" if has_min_length else "[FAIL]"
digit_status = "[PASS]" if has_digit else "[FAIL]"
upper_status = "[PASS]" if has_upper else "[FAIL]"

is_valid = has_min_length and has_digit and has_upper

# 3 & 4. Display results in a clean, formatted report
print("\n" + "=" * 60)
print("                 PASSWORD VALIDATION REPORT")
print("=" * 60)
print(f"Username: {username}")
print(f"Password: {'*' * len(password)}")

print("\n--- Validation Rules ---")
print(f"{length_status} Minimum 8 characters ({len(password)} characters)")
print(f"{digit_status} At least one digit")
print(f"{upper_status} At least one uppercase letter")

print("\n--- Result ---")
if is_valid:
    print("Password is VALID!")
    print(f"Account created successfully for {username}!")
else:
    print("Password is INVALID!")
print("=" * 60)
