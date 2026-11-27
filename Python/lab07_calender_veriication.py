print("=" * 56)
print("          CALENDAR VERIFICATION SYSTEM")
print("=" * 56)

# 1. Take input from the user
year = int(input("Enter year: "))

# 2. Validate the input
if year <= 0:
    print("Error: Please enter a positive integer year greater than 0.")
    exit()

# 3 & 4. Check leap year rules using if-else and determine calendar details
if year % 400 == 0:
    status = "LEAP YEAR"
    days_in_year = 366
    days_in_feb = 29
    reason = "Century year divisible by 400"
elif year % 100 == 0:
    status = "COMMON YEAR"
    days_in_year = 365
    days_in_feb = 28
    reason = "Century year not divisible by 400"
elif year % 4 == 0:
    status = "LEAP YEAR"
    days_in_year = 366
    days_in_feb = 29
    reason = "Divisible by 4 and not a century year"
else:
    status = "COMMON YEAR"
    days_in_year = 365
    days_in_feb = 28
    reason = "Not divisible by 4"

# 5. Display the results clearly
print("=" * 56)
print(f"Year: {year}")
print(f"Status: {status}")
print(f"Days In Year: {days_in_year} days")
print(f"Days In February: {days_in_feb} days")
print(f"Reason: {reason}")
print("=" * 56)