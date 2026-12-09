inventory = []


def add_item():
    item_id = input("Enter item ID: ")

    for item in inventory:
        if item["id"] == item_id:
            print("Item already exists!")
            return

    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    if quantity <= 0 or price <= 0:
        print("Quantity and price must be greater than zero.")
        return

    item = {
        "id": item_id,
        "name": name,
        "quantity": quantity,
        "price": price
    }

    inventory.append(item)
    print("Item added successfully!")


def search_item():
    item_id = input("Enter item ID to search: ")

    for item in inventory:
        if item["id"] == item_id:
            print("Item found:", item)
            return

    print("Item not found!")


def update_item():
    item_id = input("Enter item ID to update: ")

    for item in inventory:
        if item["id"] == item_id:
            item["name"] = input("Enter new name: ")
            quantity = int(input("Enter new quantity: "))
            price = float(input("Enter new price: "))

            if quantity <= 0 or price <= 0:
                print("Quantity and price must be greater than zero.")
                return

            item["quantity"] = quantity
            item["price"] = price

            print("Item updated successfully!")
            return

    print("Item not found!")


def delete_item():
    item_id = input("Enter item ID to delete: ")

    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            print("Item deleted successfully!")
            return

    print("Item not found!")


def view_inventory():
    if not inventory:
        print("Inventory is empty.")
        return

    for item in inventory:
        print(item)


def main():
    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add Item")
        print("2. Search Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. View Inventory")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            search_item()
        elif choice == "3":
            update_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            view_inventory()
        elif choice == "6":
            print("Exiting Inventory Manager.")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()