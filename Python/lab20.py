import os

LOG_FILE = "daily_log.txt"


def initialize_log(filename):
    if not os.path.exists(filename):
        sample_entries = [
            "09:00 AM - System server startup verified.",
            "09:30 AM - Morning attendance synchronized.",
            "10:15 AM - Network security patch applied.",
        ]
        with open(filename, "w", encoding="utf-8") as file:
            for item in sample_entries:
                file.write(item + "\n")


# --- File Handling Functions ---

def append_entry(filename, entry):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(entry + "\n")
    print(f"[SUCCESS] New entry logged to '{filename}'.")


def display_log(filename):
    print("\n" + "=" * 50)
    print("                DAILY LOG BOOK")
    print("=" * 50)
    if not os.path.exists(filename):
        print("No log entries found.")
        print("=" * 50)
        print("Total Logged Entries: 0")
        return

    with open(filename, "r", encoding="utf-8") as file:
        entries = [line.strip() for line in file if line.strip()]

    if not entries:
        print("Log file is currently empty.")
    else:
        for idx, entry in enumerate(entries, start=1):
            print(f"[{idx:02d}] {entry}")

    print("=" * 50)
    print(f"Total Logged Entries: {len(entries)}")


# --- Main Daily Log Book Loop ---

initialize_log(LOG_FILE)

print("=" * 50)
print("            OFFICE DAILY LOG BOOK")
print("=" * 50)

while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice_raw = input("Enter choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        log_entry = input("Enter log entry: ").strip()
        if log_entry:
            append_entry(LOG_FILE, log_entry)
        else:
            print("[ERROR] Log entry cannot be empty.")

    elif choice == 2:
        display_log(LOG_FILE)

    elif choice == 3:
        print("\nThank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")