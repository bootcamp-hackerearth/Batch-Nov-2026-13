
# Material Requirements Planning System

from materials import material_menu, view_materials
from products import view_product, view_bom
from mrp import calculate_material_requirements, complete_production


print("==========================================")
print("    MATERIAL REQUIREMENTS PLANNING")
print("==========================================")
print("      WATER BOTTLE MANUFACTURING")

company_name = "SRI Water Bottle Manufacturing"
product_name = "Water Bottle"

print("\nCompany Name:", company_name)
print("Product Name:", product_name)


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
        material_menu()

    elif choice == "2":
        view_materials()

    elif choice == "3":
        view_product()

    elif choice == "4":
        view_bom()

    elif choice == "5":

        quantity = input("Enter production quantity: ").strip()

        if quantity.isdigit() and int(quantity) > 0:
            calculate_material_requirements(int(quantity))
        else:
            print("Please enter a valid positive quantity!")

    elif choice == "6":

        quantity = input("Enter production quantity: ").strip()

        if quantity.isdigit() and int(quantity) > 0:
            complete_production(int(quantity))
        else:
            print("Please enter a valid positive quantity!")

    elif choice == "7":
        print("Thank you for using MRP System!")
        break

    else:
        print("Invalid choice! Please try again.")
