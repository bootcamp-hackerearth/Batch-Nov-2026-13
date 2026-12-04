
from bom import bom
from materials import materials
from products import products


def plan_production():
    print("\n--- PRODUCTION PLANNING ---")

    for product_id, product in products.items():
        print(product_id, ".", product.name)

    try:
        product_id = int(input("\nSelect Product ID: "))

        if product_id not in products:
            print("Invalid Product ID!")
            return

        quantity = int(input("Enter production quantity: "))

        if quantity <= 0:
            print("Production quantity must be greater than zero!")
            return

        product_name = products[product_id].name
        required_materials = bom[product_name]

        shortages = {}

        # Step 1: Check all material requirements
        for material_name, required_quantity in required_materials.items():

            total_required = required_quantity * quantity

            for material in materials.values():
                if material.name == material_name:

                    available_quantity = material.get_quantity()

                    if total_required > available_quantity:
                        shortages[material_name] = (
                            total_required - available_quantity
                        )

                    break

        # Step 2: Stop if materials are insufficient
        if shortages:
            print("\nProduction cannot start!")
            print("Insufficient materials:")

            for material_name, shortage in shortages.items():
                print(material_name, "- Shortage:", shortage)

            return

        # Step 3: Deduct materials after successful checking
        for material_name, required_quantity in required_materials.items():

            total_required = required_quantity * quantity

            for material in materials.values():
                if material.name == material_name:
                    material.deduct_stock(total_required)
                    break

        print("\nProduction completed successfully!")
        print("Product:", product_name)
        print("Quantity Manufactured:", quantity)
        print("Raw materials deducted from inventory.")

    except ValueError:
        print("Please enter valid numbers.")
