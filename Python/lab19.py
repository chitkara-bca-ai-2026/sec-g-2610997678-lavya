import os

NOTES_FILE = "notes.txt"


# --- File Handling Functions ---

def write_notes(filename, content):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"[SUCCESS] Notes successfully saved to '{filename}'.")


def read_notes(filename):
    if not os.path.exists(filename):
        return f"[INFO] No notes file ('{filename}') exists yet."
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


# --- Main Notes Management Loop ---

print("=" * 60)
print("              STUDENT NOTES MANAGEMENT SYSTEM")
print("=" * 60)

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice_raw = input("Enter your choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        content = input("Enter notes to save: ")
        write_notes(NOTES_FILE, content)

    elif choice == 2:
        print(f"\n--- Saved Content ({NOTES_FILE}) ---")
        retrieved = read_notes(NOTES_FILE)
        print(retrieved)

    elif choice == 3:
        print("\nThank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")