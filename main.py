from materials import MaterialManager
from products import ProductManager
from mrp import MRP

material_manager = MaterialManager()
product_manager = ProductManager()

mrp = MRP(material_manager, product_manager)


print("==========================================")
print("    MATERIAL REQUIREMENTS PLANNING")
print("==========================================")
print("      WOODEN CHAIR MANUFACTURING")

company_name = "Wooden Chair Manufacturing"

print("\nCompany Name:", company_name)


while True:

    print("\nMAIN MENU")
    print("1. Material Management")
    print("2. View Materials")
    print("3. View Product")
    print("4. View Bill of Materials")
    print("5. Production Planning")
    print("6. Complete Production")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\nMATERIAL MANAGEMENT")
        print("1. Add Material")
        print("2. Update Stock")
        print("3. Back to Main Menu")

        material_choice = input("Enter your choice: ")

        if material_choice == "1":
            material_manager.add_material()

        elif material_choice == "2":
            material_manager.update_stock()

        elif material_choice == "3":
            print("Returning to main menu...")

        else:
            print("Invalid choice!")

    elif choice == "2":
        material_manager.view_materials()

    elif choice == "3":
        product_manager.view_product()

    elif choice == "4":
        product_manager.view_bom()

    elif choice == "5":

        quantity = input("Enter production quantity: ").strip()

        if quantity.isdigit() and int(quantity) > 0:
            mrp.calculate_material_requirements(int(quantity))
        else:
            print("Please enter a valid positive quantity!")

    elif choice == "6":

        quantity = input("Enter production quantity: ").strip()

        if quantity.isdigit() and int(quantity) > 0:
            mrp.complete_production(int(quantity))
        else:
            print("Please enter a valid positive quantity!")

    elif choice == "7":
        print("Thank you for using MRP System!")
        break

    else:
        print("Invalid choice! Please try again.")
