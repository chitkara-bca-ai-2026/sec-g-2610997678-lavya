# --- Dedicated Arithmetic & Helper Functions ---

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    return base ** exp


def format_number(n):
    if isinstance(n, float) and n.is_integer():
        return int(n)
    return n


def read_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("[ERROR] Invalid number. Please enter a valid numeric value.")


# --- Main Utility Calculator Loop ---

history = []

print("=" * 60)
print("          ENTERPRISE MODULAR UTILITY CALCULATOR")
print("=" * 60)

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (default: square)")
    print("7. View Calculation History")
    print("8. Exit")

    choice_raw = input("Enter your choice (1-8): ").strip()
    try:
        choice = int(choice_raw)
    except ValueError:
        print("[ERROR] Invalid choice. Please enter a number from 1 to 8.")
        continue

    if choice < 1 or choice > 8:
        print("[ERROR] Choice out of range. Please select an option from 1 to 8.")
        continue

    if choice == 1:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        result = format_number(add(a, b))
        a_fmt, b_fmt = format_number(a), format_number(b)
        record = f"{a_fmt} + {b_fmt} = {result}"
        history.append(record)
        print(f"[RESULT] {record}")

    elif choice == 2:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        result = format_number(subtract(a, b))
        a_fmt, b_fmt = format_number(a), format_number(b)
        record = f"{a_fmt} - {b_fmt} = {result}"
        history.append(record)
        print(f"[RESULT] {record}")

    elif choice == 3:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        result = format_number(multiply(a, b))
        a_fmt, b_fmt = format_number(a), format_number(b)
        record = f"{a_fmt} * {b_fmt} = {result}"
        history.append(record)
        print(f"[RESULT] {record}")

    elif choice == 4:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        a_fmt, b_fmt = format_number(a), format_number(b)
        if b == 0:
            print("[ERROR] Division by zero is not allowed.")
        else:
            raw_res = divide(a, b)
            result = format_number(round(raw_res, 6) if isinstance(raw_res, float) else raw_res)
            record = f"{a_fmt} / {b_fmt} = {result}"
            history.append(record)
            print(f"[RESULT] {record}")

    elif choice == 5:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        a_fmt, b_fmt = format_number(a), format_number(b)
        if b == 0:
            print("[ERROR] Modulus by zero is not allowed.")
        else:
            result = format_number(modulus(a, b))
            record = f"{a_fmt} % {b_fmt} = {result}"
            history.append(record)
            print(f"[RESULT] {record}")

    elif choice == 6:
        base = read_number("Enter base number: ")
        exp_raw = input("Enter exponent (press Enter to square, default=2): ").strip()
        base_fmt = format_number(base)
        if exp_raw == "":
            result = format_number(power(base))
            record = f"{base_fmt} ^ 2 = {result}"
        else:
            try:
                exp = float(exp_raw)
            except ValueError:
                print("[ERROR] Invalid exponent. Please enter a numeric value.")
                continue
            result = format_number(power(base, exp))
            exp_fmt = format_number(exp)
            record = f"{base_fmt} ^ {exp_fmt} = {result}"
        history.append(record)
        print(f"[RESULT] {record}")

    elif choice == 7:
        print("\n--- Calculation History ---")
        if not history:
            print("No calculations performed yet in this session.")
        else:
            for idx, entry in enumerate(history, start=1):
                print(f"{idx}. {entry}")

    elif choice == 8:
        print("\nExiting Utility Calculator. Goodbye!")
        break