
from bom import bom
from materials import materials
from products import products


def calculate_requirements():
    print("\n--- MATERIAL REQUIREMENTS PLANNING ---")

    # Display available products
    for product_id, product in products.items():
        print(product_id, ".", product["name"])

    try:
        product_id = int(input("\nSelect Product ID: "))

        if product_id not in products:
            print("Invalid Product ID!")
            return

        quantity = int(input("Enter production quantity: "))

        if quantity <= 0:
            print("Production quantity must be greater than zero!")
            return

        product_name = products[product_id]["name"]

        required_materials = bom[product_name]

        print("\n--- MATERIAL REQUIREMENTS ---")
        print("Product:", product_name)
        print("Production Quantity:", quantity)

        for material_name, required_quantity in required_materials.items():

            total_required = required_quantity * quantity

            available_quantity = 0

            for material in materials.values():
                if material["name"] == material_name:
                    available_quantity = material["quantity"]
                    break

            shortage = total_required - available_quantity

            print("\nMaterial:", material_name)
            print("Required:", total_required)
            print("Available:", available_quantity)

            if shortage > 0:
                print("Shortage:", shortage)
            else:
                print("Shortage: 0")
                print("Stock is sufficient.")
    except ValueError:
        print("Please enter valid numbers.")
