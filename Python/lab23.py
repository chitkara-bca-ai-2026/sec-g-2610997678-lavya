import os

MARKS_FILE = "student_marks.txt"


def initialize_marks_file(filename):
    if not os.path.exists(filename):
        sample_records = [
            ("Aman", 85),
            ("Riya", 92),
            ("Karan", 78),
        ]
        with open(filename, "w", encoding="utf-8") as file:
            for name, marks in sample_records:
                file.write(f"{name},{marks}\n")


# --- File Handling & Calculation Functions ---

def store_student(filename, name, marks):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored in '{filename}'.")


def display_and_calculate_average(filename):
    print("\n" + "=" * 52)
    print("           STUDENT MARKS & CLASS AVERAGE")
    print("=" * 52)

    if not os.path.exists(filename):
        print(f"[INFO] File '{filename}' does not exist yet.")
        print("=" * 52)
        return

    records = []
    marks_list = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            cleaned = line.strip()
            if not cleaned or "," not in cleaned:
                continue
            parts = cleaned.split(",", 1)
            student_name = parts[0].strip()
            try:
                student_marks = int(parts[1].strip())
            except ValueError:
                continue
            records.append((student_name, student_marks))
            marks_list.append(student_marks)

    if not records:
        print("No student records found.")
        print("=" * 52)
        return

    print(f"{'Sr. No.':<10}{'Student Name':<22}{'Marks Obtained':<16}")
    print("-" * 52)
    for idx, (student_name, student_marks) in enumerate(records, start=1):
        print(f"{idx:<10}{student_name:<22}{student_marks:<16}")

    total_students = len(marks_list)
    total_marks = sum(marks_list)
    class_average = total_marks / total_students

    print("-" * 52)
    print(f"Total Students : {total_students}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {class_average:.2f}")
    print("=" * 52)


# --- Main File Handling Tool Loop ---

initialize_marks_file(MARKS_FILE)

print("=" * 52)
print("          STUDENT MARKS FILE HANDLING TOOL")
print("=" * 52)

while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice_raw = input("Enter choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        display_and_calculate_average(MARKS_FILE)

    elif choice == 2:
        name = input("Enter Student Name: ").strip()
        if not name:
            print("[ERROR] Student name cannot be empty.")
            continue

        marks_raw = input("Enter Marks (0-100): ").strip()
        try:
            marks = int(marks_raw)
        except ValueError:
            print("[ERROR] Invalid marks. Please enter an integer between 0 and 100.")
            continue

        if marks < 0 or marks > 100:
            print("[ERROR] Marks must be within the range 0 to 100.")
            continue

        store_student(MARKS_FILE, name, marks)

    elif choice == 3:
        print("\nThank you for using Student Marks File Handling Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")