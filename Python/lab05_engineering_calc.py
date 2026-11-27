import math

print("=" * 60)
print("              ENGINEERING CALCULATION TOOL")
print("=" * 60)

# 1–3. Accept numerical value and exponent, then calculate power and square root
value = float(input("Enter a numerical value: "))
exponent = float(input("Enter an exponent: "))

power_result = math.pow(value, exponent)
sqrt_result = math.sqrt(value)

# 4. Accept a decimal measurement and find ceil and floor values
decimal_value = float(input("Enter a decimal measurement: "))

ceil_value = math.ceil(decimal_value)
floor_value = math.floor(decimal_value)

# 5. Display all calculated results
print("\n--- Results ---")
print(f"{'Value':<18}: {value}")
print(f"{'Exponent':<18}: {exponent}")
print(f"{'Power (pow)':<18}: {power_result}")
print(f"{'Square Root (sqrt)':<18}: {sqrt_result:.4f}")
print(f"{'Decimal Value':<18}: {decimal_value}")
print(f"{'Ceil Value':<18}: {ceil_value}")
print(f"{'Floor Value':<18}: {floor_value}")