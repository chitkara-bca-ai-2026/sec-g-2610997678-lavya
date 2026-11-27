print("=" * 60)
print("          STUDENT INFORMATION MANAGEMENT SYSTEM")
print("=" * 60)

# 1. Initial Data Setup (Nested dictionary keyed by string Roll Number)
students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [85, 90, 78],
    },
    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [92, 88, 95],
    },
    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [74, 80, 82],
    },
}

# 2. Control Flow (while True menu loop)
while True:
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice_input = input("Enter your choice (1-7): ").strip()
    if not choice_input.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 7.")
        continue

    choice = int(choice_input)

    # 1. View All Students using .items()
    if choice == 1:
        print("\n--- Enrolled Student Records ---")
        if not students:
            print("No student records found.")
        else:
            for roll_no, info in students.items():
                print(
                    f"Roll No: {roll_no} | Name: {info['Name']} | Branch: {info['Branch']} "
                    f"| Sem: {info['Semester']} | Marks: {info['Marks']}"
                )
        print(f"Total Enrolled Students: {len(students)}")

    # 2. Search Student by Roll Number using .get()
    elif choice == 2:
        roll_search = input("Enter Roll Number to search: ").strip()
        record = students.get(roll_search)
        if record:
            print(f"\n[FOUND] Record for Roll No {roll_search}:")
            print(f"{'Name':<10}: {record['Name']}")
            print(f"{'Branch':<10}: {record['Branch']}")
            print(f"{'Semester':<10}: {record['Semester']}")
            print(f"{'Marks':<10}: {record['Marks']}")
        else:
            print(f"[NOT FOUND] No student record found with Roll No {roll_search}.")

    # 3. Register New Student with unique Roll Number validation
    elif choice == 3:
        print("\n--- Register New Student ---")
        roll_no = input("Enter Roll Number: ").strip()
        if not roll_no:
            print("[ERROR] Roll Number cannot be empty.")
            continue
        if roll_no in students:
            print(f"[ERROR] Roll Number {roll_no} already exists. Registration cancelled.")
            continue

        name = input("Enter Student Name: ").strip()
        branch = input("Enter Branch (e.g., BCA AI): ").strip()
        semester = input("Enter Semester: ").strip()

        print("Enter marks obtained in 3 subjects:")
        marks = []
        valid_marks = True
        for i in range(1, 4):
            m_input = input(f"Subject {i}: ").strip()
            try:
                mark_val = int(m_input)
                if mark_val < 0 or mark_val > 100:
                    print("[ERROR] Marks must be between 0 and 100.")
                    valid_marks = False
                    break
                marks.append(mark_val)
            except ValueError:
                print("[ERROR] Please enter a valid integer for marks.")
                valid_marks = False
                break

        if valid_marks and name and branch and semester:
            students[roll_no] = {
                "Name": name,
                "Branch": branch,
                "Semester": semester,
                "Marks": marks,
            }
            print(f"[SUCCESS] Student '{name}' (Roll No: {roll_no}) registered successfully.")
        elif valid_marks:
            print("[ERROR] Name, Branch, and Semester are required.")

    # 4. Update Student Details
    elif choice == 4:
        print("\n--- Update Student Details ---")
        roll_no = input("Enter Roll Number to update: ").strip()
        if roll_no not in students:
            print(f"[ERROR] Roll Number {roll_no} not found.")
            continue

        record = students[roll_no]
        print(f"Current -> Name: {record['Name']}, Branch: {record['Branch']}, Semester: {record['Semester']}, Marks: {record['Marks']}")
        print("What would you like to update?")
        print("1. Name")
        print("2. Branch")
        print("3. Semester")
        print("4. Marks (3 subjects)")

        sub_choice = input("Enter field choice (1-4): ").strip()
        if sub_choice == "1":
            new_name = input("Enter new Name: ").strip()
            if new_name:
                record["Name"] = new_name
                print("[SUCCESS] Name updated.")
        elif sub_choice == "2":
            new_branch = input("Enter new Branch: ").strip()
            if new_branch:
                record["Branch"] = new_branch
                print("[SUCCESS] Branch updated.")
        elif sub_choice == "3":
            new_sem = input("Enter new Semester: ").strip()
            if new_sem:
                record["Semester"] = new_sem
                print("[SUCCESS] Semester updated.")
        elif sub_choice == "4":
            updated_marks = []
            ok = True
            for i in range(1, 4):
                try:
                    m = int(input(f"Enter new marks for Subject {i}: ").strip())
                    if 0 <= m <= 100:
                        updated_marks.append(m)
                    else:
                        print("[ERROR] Marks must be between 0 and 100.")
                        ok = False
                        break
                except ValueError:
                    print("[ERROR] Invalid integer for marks.")
                    ok = False
                    break
            if ok:
                record["Marks"] = updated_marks
                print("[SUCCESS] Marks updated.")
        else:
            print("[ERROR] Invalid field choice.")

    # 5. View Academic Performance
    elif choice == 5:
        print("\n--- Academic Performance ---")
        roll_no = input("Enter Roll Number: ").strip()
        record = students.get(roll_no)
        if not record:
            print(f"[ERROR] Roll Number {roll_no} not found.")
            continue

        marks = record["Marks"]
        total_marks = sum(marks)
        max_total = len(marks) * 100
        percentage = (total_marks / max_total) * 100 if max_total > 0 else 0.0
        passed_all = all(m >= 40 for m in marks) and percentage >= 40
        status = "PASS" if passed_all else "FAIL"

        print(f"Roll No    : {roll_no}")
        print(f"Name       : {record['Name']} ({record['Branch']}, Sem {record['Semester']})")
        print(f"Marks      : {marks}")
        print(f"Total Marks: {total_marks} / {max_total}")
        print(f"Percentage : {percentage:.2f}%")
        print(f"Result     : {status}")

    # 6. Delete Student Record using .pop()
    elif choice == 6:
        print("\n--- Delete Student Record ---")
        roll_no = input("Enter Roll Number to delete: ").strip()
        removed = students.pop(roll_no, None)
        if removed:
            print(f"[SUCCESS] Record for '{removed['Name']}' (Roll No: {roll_no}) deleted.")
        else:
            print(f"[ERROR] Roll Number {roll_no} not found.")

    # 7. Exit
    elif choice == 7:
        print("\nExiting Student Information Management System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 7.")