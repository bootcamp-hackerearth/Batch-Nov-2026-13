
from materials import display_materials, add_material
from products import display_products, add_product
from bom import display_bom
from inventory import display_inventory, update_stock
from mrp import calculate_requirements
from production import plan_production


def display_menu():
    print("\n===================================")
    print(" BICYCLE MANUFACTURING MRP SYSTEM")
    print("===================================")

    print("1. Manage Materials")
    print("2. Manage Products")
    print("3. View Bill of Materials")
    print("4. Check Inventory")
    print("5. Calculate Material Requirements")
    print("6. Production Planning")
    print("7. Exit")


while True:
    display_menu()

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        print("\n--- MATERIAL MANAGEMENT ---")
        print("1. View Materials")
        print("2. Add Material")
        print("3. Back to Main Menu")

        material_choice = input("Enter your choice: ")

        if material_choice == "1":
            display_materials()

        elif material_choice == "2":
            add_material()

        elif material_choice == "3":
            print("Returning to main menu...")

        else:
            print("Invalid choice!")

    elif choice == "2":
        print("\n--- PRODUCT MANAGEMENT ---")
        print("1. View Products")
        print("2. Add Product")
        print("3. Back to Main Menu")

        product_choice = input("Enter your choice: ")

        if product_choice == "1":
            display_products()

        elif product_choice == "2":
            add_product()

        elif product_choice == "3":
            print("Returning to main menu...")

        else:
            print("Invalid choice!")

    elif choice == "3":
        display_bom()

    elif choice == "4":
        print("\n--- INVENTORY MANAGEMENT ---")
        print("1. View Inventory")
        print("2. Add Stock")
        print("3. Back to Main Menu")

        inventory_choice = input("Enter your choice: ")

        if inventory_choice == "1":
            display_inventory()

        elif inventory_choice == "2":
            update_stock()

        elif inventory_choice == "3":
            print("Returning to main menu...")

        else:
            print("Invalid choice!")

    elif choice == "5":
        calculate_requirements()

    elif choice == "6":
        plan_production()

    elif choice == "7":
        print("Thank you for using Bicycle MRP System!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
