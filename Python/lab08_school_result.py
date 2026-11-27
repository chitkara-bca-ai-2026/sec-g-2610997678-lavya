print("=" * 60)
print("              SCHOOL RESULT PROCESSING")
print("=" * 60)

# 1. Accept student details
student_name = input("Enter Student Name : ")
roll_number = input("Enter Roll Number  : ")

# 2. Input marks for 5 subjects using a loop with validation & pass/fail check
print("\n--- Enter Marks for 5 Subjects (0-100) ---")
marks_list = []
failed_subject = False

for i in range(1, 6):
    mark = float(input(f"Enter marks for Subject {i}: "))
    if mark < 0 or mark > 100:
        print("Error: Marks must be between 0 and 100. Exiting program.")
        exit()
    if mark < 40:
        failed_subject = True
    marks_list.append(mark)

# 3. Calculate total and percentage
total_marks = sum(marks_list)
percentage = (total_marks / 500) * 100

# 4. Assign Result, Grade, and Remark
if failed_subject:
    result = "FAIL"
    grade = "F"
    remark = "Failed in one or more subjects"
else:
    result = "PASS"
    if percentage >= 90:
        grade = "A+"
        remark = "Outstanding"
    elif percentage >= 80:
        grade = "A"
        remark = "Excellent"
    elif percentage >= 70:
        grade = "B"
        remark = "Very Good"
    elif percentage >= 60:
        grade = "C"
        remark = "Good"
    elif percentage >= 50:
        grade = "D"
        remark = "Satisfactory"
    elif percentage >= 40:
        grade = "E"
        remark = "Pass"
    else:
        grade = "F"
        remark = "Fail"

# 5. Display formatted Report Card
print("\n" + "=" * 60)
print("                    STUDENT REPORT CARD")
print("=" * 60)
print(f"{'Student Name':<16}: {student_name}")
print(f"{'Roll Number':<16}: {roll_number}")
print("-" * 60)
print(f"{'Total Marks':<16}: {total_marks} / 500.0")
print(f"{'Percentage':<16}: {percentage:.2f}%")
print(f"{'Result':<16}: {result}")
print(f"{'Grade':<16}: {grade}")
print(f"{'Remarks':<16}: {remark}")
print("=" * 60)