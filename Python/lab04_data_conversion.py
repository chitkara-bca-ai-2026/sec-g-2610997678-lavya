print("=" * 64)
print("                    DATA CONVERSION UTILITY")
print("=" * 64)

# 1. Take product name as string, price as float, and quantity as int
product_name = input("Enter Product Name : ")
price = float(input("Enter Price        : "))
quantity = int(input("Enter Quantity     : "))

# 2. Calculate total price and convert final amount to string
total_price = price * quantity
amount_str = str(total_price)

# 3. Display type casting summary using type()
print("\n" + "-" * 60)
print("                     TYPE CASTING SUMMARY")
print("-" * 60)
print(f"{'Variable':<15}{'Value':<15}{'Python Type'}")
print(f"{'product_name':<15}{str(product_name):<15}{type(product_name)}")
print(f"{'price':<15}{str(price):<15}{type(price)}")
print(f"{'quantity':<15}{str(quantity):<15}{type(quantity)}")
print(f"{'total_price':<15}{str(total_price):<15}{type(total_price)}")
print(f"{'amount_str':<15}{amount_str:<15}{type(amount_str)}")

# 4. Display the tax invoice
print("\n" + "=" * 64)
print("                          TAX INVOICE")
print("=" * 64)
print(f"Product Name   : {product_name}")
print(f"Price per Unit : Rs. {price:.2f}")
print(f"Quantity       : {quantity}")
print("-" * 64)
print(f"Invoice Total  : Rs. {amount_str}")
print("=" * 64)