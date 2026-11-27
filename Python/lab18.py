# --- Recursive Mathematical Functions ---

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# --- Main Learning Tool Loop ---

print("=" * 60)
print("                 MATHEMATICS LEARNING TOOL")
print("=" * 60)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice_raw = input("Enter your choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        num_raw = input("Enter a non-negative integer: ").strip()
        try:
            num = int(num_raw)
        except ValueError:
            print("[ERROR] Please enter a valid integer.")
            continue

        if num < 0:
            print("[ERROR] Factorial is only defined for non-negative integers (>= 0).")
            continue

        result = factorial(num)
        print(f"[RESULT] Factorial of {num} ({num}!) = {result}")

    elif choice == 2:
        terms_raw = input("Enter number of terms to generate: ").strip()
        try:
            terms = int(terms_raw)
        except ValueError:
            print("[ERROR] Please enter a valid integer.")
            continue

        if terms < 0:
            print("[ERROR] Number of terms must be non-negative (>= 0).")
            continue

        series = [fibonacci(i) for i in range(terms)]
        print(f"[RESULT] Fibonacci series ({terms} terms): {series}")

    elif choice == 3:
        print("\nThank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")