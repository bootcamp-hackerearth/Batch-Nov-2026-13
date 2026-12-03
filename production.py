
from bom import bom
from materials import materials
from products import products


def plan_production():
    print("\n--- PRODUCTION PLANNING ---")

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

        # Check whether enough materials are available
        shortages = {}

        for material_name, required_quantity in required_materials.items():

            total_required = required_quantity * quantity
            available_quantity = 0

            for material in materials.values():
                if material["name"] == material_name:
                    available_quantity = material["quantity"]
                    break

            if total_required > available_quantity:
                shortages[material_name] = (
                    total_required - available_quantity
                )

        # Stop production if materials are insufficient
        if shortages:
            print("\nProduction cannot start!")
            print("Insufficient materials:")

            for material_name, shortage in shortages.items():
                print(material_name, "- Shortage:", shortage)

            return

        # Deduct the required materials from inventory
        for material_name, required_quantity in required_materials.items():

            total_required = required_quantity * quantity

            for material in materials.values():
                if material["name"] == material_name:
                    material["quantity"] -= total_required
                    break

        print("\nProduction completed successfully!")
        print("Product:", product_name)
        print("Quantity Manufactured:", quantity)
        print("Raw materials deducted from inventory.")

    except ValueError:
        print("Please enter valid numbers.")
