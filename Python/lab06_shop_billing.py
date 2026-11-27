print("=" * 56)
print("              CLOTHING STORE BILLING SYSTEM")
print("=" * 56)

# 1–4. Accept inputs from the user
customer_name = input("Enter Customer Name: ")
garment_name = input("Enter Garment Name: ")
price = float(input("Enter Price of one garment: "))
quantity = int(input("Enter Number of Garments: "))

# 5. Calculate total cost
total_amount = price * quantity

# 6. Display the bill
print("=" * 56)
print("                         BILL")
print("=" * 56)
print(f"{'Customer Name':<15}: {customer_name}")
print(f"{'Garment Name':<15}: {garment_name}")
print(f"{'Price per unit':<15}: Rs. {price}")
print(f"{'Quantity':<15}: {quantity}")
print(f"{'Total Amount':<15}: Rs. {total_amount}")
print("=" * 56)
