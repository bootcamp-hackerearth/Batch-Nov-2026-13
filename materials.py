materials = {
    "Wooden Seat": 20,
    "Wooden Legs": 60,
    "Screws": 300
}


def view_materials():
    print("AVAILABLE MATERIALS")
    print("------------------------------")

    for material, quantity in materials.items():
        print(f"{material}: {quantity}")


def add_material():
    material_name = input("Enter material name: ").strip()

    if material_name == "":
        print("Material name cannot be empty!")
        return

    if material_name in materials:
        print("Material already exists!")
        return

    quantity_input = input("Enter available quantity: ").strip()

    if not quantity_input.isdigit():
        print("Please enter a valid positive number!")
        return

    materials[material_name] = int(quantity_input)
    print("Material added successfully!")


def update_stock():
    view_materials()

    material_name = input("\nEnter material name to update: ").strip()

    if material_name not in materials:
        print("Material not found!")
        return

    quantity_input = input("Enter received stock quantity: ").strip()

    if not quantity_input.isdigit():
        print("Please enter a valid positive number!")
        return

    materials[material_name] += int(quantity_input)

    print("Stock added successfully!")
    print("New available stock:", materials[material_name])


def material_menu():
    while True:
        print("MATERIAL MANAGEMENT")
        print("------------------------------")
        print("1. View Materials")
        print("2. Add Material")
        print("3. Update Stock")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_materials()

        elif choice == "2":
            add_material()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")
