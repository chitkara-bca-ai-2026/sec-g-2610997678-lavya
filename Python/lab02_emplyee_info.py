# 1. Take input from the user and print each variable's data type
emp_name = input("Enter Employee Name: ")
print("Data type:", type(emp_name))

emp_id = int(input("Enter Employee ID: "))
print("Data type:", type(emp_id))

salary = float(input("Enter Salary: "))
print("Data type:", type(salary))

department = input("Enter Department: ")
print("Data type:", type(department))

active_input = input("Is the employee active? (yes/no): ").strip().lower()
is_active = active_input in ("yes", "y", "true", "1")
print("Data type:", type(is_active))

# 2. Display all details in a clean formatted output
print("\n--- Employee Details ---")
print(f"{'Name':<12}: {emp_name}")
print(f"{'ID':<12}: {emp_id}")
print(f"{'Salary':<12}: {salary}")
print(f"{'Department':<12}: {department}")
print(f"{'Active':<12}: {is_active}")