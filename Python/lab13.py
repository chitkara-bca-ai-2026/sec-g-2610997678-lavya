print("=" * 60)
print("                 INVENTORY CONTROL SYSTEM")
print("=" * 60)

# Initialize inventory with at least 4 products
inventory = ["Notebook", "Pen", "Ruler", "Eraser"]

while True:
    print("\nSelect an operation:")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")

    choice_input = input("Enter your choice (1-5): ").strip()
    if not choice_input.isdigit():
        print("[ERROR] Invalid input. Please enter a number from 1 to 5.")
        continue

    choice = int(choice_input)

    if choice == 1:
        print("\n--- Current Inventory ---")
        if not inventory:
            print("Inventory is currently empty.")
        else:
            for idx, item in enumerate(inventory, start=1):
                print(f"{idx}. {item}")

    elif choice == 2:
        new_item = input("Enter item name to add: ").strip()
        if new_item:
            inventory.append(new_item)
            print(f"[SUCCESS] '{new_item}' added to Inventory.")
        else:
            print("[ERROR] Item name cannot be empty.")

    elif choice == 3:
        item_to_remove = input("Enter item name to remove: ").strip()
        if item_to_remove in inventory:
            inventory.remove(item_to_remove)
            print(f"[SUCCESS] '{item_to_remove}' removed from Inventory.")
        else:
            print(f"[ERROR] '{item_to_remove}' not found in Inventory.")

    elif choice == 4:
        inventory.sort()
        print("[SUCCESS] Inventory sorted alphabetically.")
        print("Updated Inventory:")
        for idx, item in enumerate(inventory, start=1):
            print(f"{idx}. {item}")

    elif choice == 5:
        print("\nThank you for using the Inventory Control System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select a number between 1 and 5.")