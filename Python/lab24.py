import csv
import os

CSV_FILE = "students_data.csv"


def initialize_csv(filename):
    if not os.path.exists(filename):
        rows = [
            ["Roll No", "Name", "Subject", "Marks"],
            ["201", "Aman", "Python", "85"],
            ["202", "Riya", "Python", "42"],
            ["203", "Karan", "Python", "78"],
            ["204", "Neha", "Python", "36"],
            ["205", "Kabir", "Python", "91"],
            ["206", "Pooja", "Python", "50"],
        ]
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(rows)


# --- CSV Reading & Filtering Functions ---

def read_all_students(filename):
    print("\n" + "=" * 54)
    print("              ALL ENROLLED STUDENTS")
    print("=" * 54)

    if not os.path.exists(filename):
        print(f"[INFO] File '{filename}' does not exist.")
        print("=" * 54)
        return

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        students = list(reader)

    if not students:
        print("No student records found.")
        print("=" * 54)
        return

    print(f"{'Roll No':<12}{'Name':<16}{'Subject':<16}{'Marks':<10}")
    print("-" * 54)
    for row in students:
        roll_no = row.get("Roll No", "").strip()
        name = row.get("Name", "").strip()
        subject = row.get("Subject", "").strip()
        marks = row.get("Marks", "").strip()
        print(f"{roll_no:<12}{name:<16}{subject:<16}{marks:<10}")

    print("-" * 54)
    print(f"Total Records: {len(students)}")
    print("=" * 54)


def filter_students_above_threshold(filename, threshold=50):
    print("\n" + "=" * 54)
    print(f"          STUDENTS WITH MARKS > {threshold}")
    print("=" * 54)

    if not os.path.exists(filename):
        print(f"[INFO] File '{filename}' does not exist.")
        print("=" * 54)
        return

    qualified = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_marks = row.get("Marks", "").strip()
            try:
                marks_val = int(raw_marks)
            except ValueError:
                continue
            if marks_val > threshold:
                qualified.append((
                    row.get("Roll No", "").strip(),
                    row.get("Name", "").strip(),
                    row.get("Subject", "").strip(),
                    marks_val,
                ))

    if not qualified:
        print(f"No students scored strictly above {threshold}.")
    else:
        print(f"{'Roll No':<12}{'Name':<16}{'Subject':<16}{'Marks':<10}")
        print("-" * 54)
        for roll_no, name, subject, marks_val in qualified:
            print(f"{roll_no:<12}{name:<16}{subject:<16}{marks_val:<10}")

    print("-" * 54)
    print(f"Qualified Students Count: {len(qualified)}")
    print("=" * 54)


# --- Main Student Result Analysis Loop ---

initialize_csv(CSV_FILE)

print("=" * 54)
print("          STUDENT RESULT ANALYSIS SYSTEM")
print("=" * 54)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice_raw = input("Enter choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        read_all_students(CSV_FILE)

    elif choice == 2:
        filter_students_above_threshold(CSV_FILE, 50)

    elif choice == 3:
        print("\nThank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")