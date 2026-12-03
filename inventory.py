
from materials import materials


def display_inventory():
    print("\n--- CURRENT INVENTORY ---")

    for material_id, material in materials.items():
        print(
            material_id,
            material["name"],
            "| Available Stock:",
            material["quantity"]
        )


def update_stock():
    display_inventory()

    try:
        material_id = int(input("\nEnter Material ID: "))

        if material_id not in materials:
            print("Material not found!")
            return

        quantity = int(input("Enter quantity to add: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        materials[material_id]["quantity"] += quantity

        print("Stock updated successfully!")

    except ValueError:
        print("Please enter valid numbers.")
