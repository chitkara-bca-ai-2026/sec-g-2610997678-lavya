# --- Required Functions ---

def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks) if marks else 0.0
    return total, average


def display_student(roll, student):
    total, average = calculate_results(student["marks"])
    print(
        f"Roll No: {roll} | Name: {student['name']} | Marks: {student['marks']} "
        f"| Total: {total} | Average: {average:.2f}%"
    )


def add_student(records, roll, name, marks):
    if roll in records:
        print(f"[ERROR] Student with Roll Number '{roll}' already exists.")
        return False
    records[roll] = {
        "name": name,
        "marks": marks,
    }
    print(f"[SUCCESS] Student '{name}' (Roll No: {roll}) added successfully.")
    return True


# --- Initial Data Setup ---

students = {
    "101": {"name": "Aarav", "marks": [85, 90, 78]},
    "102": {"name": "Diya", "marks": [92, 88, 95]},
    "103": {"name": "Rohan", "marks": [74, 80, 82]},
}

print("=" * 60)
print("              STUDENT RECORDS MANAGEMENT SYSTEM")
print("=" * 60)

# --- Menu Loop ---

while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice_raw = input("Enter your choice (1-4): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 4.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        print("\n--- All Student Records ---")
        if not students:
            print("No student records available.")
        else:
            for roll, student in students.items():
                display_student(roll, student)
            print(f"Total Students: {len(students)}")

    elif choice == 2:
        print("\n--- Add New Student ---")
        roll = input("Enter Roll Number: ").strip()
        if not roll:
            print("[ERROR] Roll Number cannot be empty.")
            continue
        if roll in students:
            print(f"[ERROR] Student with Roll Number '{roll}' already exists.")
            continue

        name = input("Enter Student Name: ").strip()
        if not name:
            print("[ERROR] Student Name cannot be empty.")
            continue

        marks = []
        valid = True
        for i in range(1, 4):
            m_raw = input(f"Enter marks for Subject {i}: ").strip()
            try:
                mark = int(m_raw)
                if mark < 0 or mark > 100:
                    print("[ERROR] Marks must be between 0 and 100.")
                    valid = False
                    break
                marks.append(mark)
            except ValueError:
                print("[ERROR] Invalid marks. Please enter an integer.")
                valid = False
                break

        if valid:
            add_student(students, roll, name, marks)

    elif choice == 3:
        print("\n--- Search Student ---")
        roll = input("Enter Roll Number to search: ").strip()
        student = students.get(roll)
        if student:
            display_student(roll, student)
        else:
            print(f"[NOT FOUND] No student found with Roll Number '{roll}'.")

    elif choice == 4:
        print("\nThank you for using the Student Records System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 4.")