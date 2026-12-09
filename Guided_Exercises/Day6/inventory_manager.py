
# Inventory Manager

inventory = []

while True:
    print("\n--- INVENTORY MANAGER ---")
    print("1. Add Item")
    print("2. Search Item")
    print("3. Update Item")
    print("4. Delete Item")
    print("5. Display Inventory")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item_id = input("Enter Item ID: ")
        item_name = input("Enter Item Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        item = {
            "id": item_id,
            "name": item_name,
            "quantity": quantity,
            "price": price
        }

        inventory.append(item)
        print("Item added successfully!")

    elif choice == "2":
        search_id = input("Enter Item ID to search: ")

        found = False

        for item in inventory:
            if item["id"] == search_id:
                print("Item Found:", item)
                found = True

        if found == False:
            print("Item not found!")

    elif choice == "3":
        update_id = input("Enter Item ID to update: ")

        found = False

        for item in inventory:
            if item["id"] == update_id:
                item["quantity"] = int(input("Enter New Quantity: "))
                item["price"] = float(input("Enter New Price: "))

                print("Item updated successfully!")
                found = True

        if found == False:
            print("Item not found!")

    elif choice == "4":
        delete_id = input("Enter Item ID to delete: ")

        found = False

        for item in inventory:
            if item["id"] == delete_id:
                inventory.remove(item)
                print("Item deleted successfully!")
                found = True
                break

        if found == False:
            print("Item not found!")

    elif choice == "5":
        print("\nInventory Details:")

        for item in inventory:
            print(item)

    elif choice == "6":
        print("Exiting Inventory Manager...")
        break

    else:
        print("Invalid choice!")
