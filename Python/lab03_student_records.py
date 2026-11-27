print("=" * 40)
print("        STUDENT RECORD DISPLAY")
print("=" * 40)

# 1. Take input from the user
student_name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
marks = float(input("Enter Marks: "))

# 2. Display the details in a formatted output using f-strings
print("\n" + "-" * 40)
print("Student Details:")
print(f"{'Name':<6}: {student_name}")
print(f"{'Age':<6}: {age}")
print(f"{'Marks':<6}: {marks}")
print("-" * 40)