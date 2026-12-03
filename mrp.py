from materials import materials
from products import bill_of_materials


def calculate_material_requirements(production_quantity):

    print("MATERIAL REQUIREMENTS REPORT")
    print("==========================================")
    print("Production Quantity:", production_quantity)

    total_shortage = False

    for material, quantity_per_product in bill_of_materials.items():

        required_quantity = quantity_per_product * production_quantity
        available_quantity = materials.get(material, 0)

        shortage = required_quantity - available_quantity

        print("Material:", material)
        print("Required Quantity:", required_quantity)
        print("Available Quantity:", available_quantity)

        if shortage > 0:
            print("Shortage:", shortage)
            total_shortage = True

        else:
            print("Shortage: 0")
            print("Extra Available:", abs(shortage))

    print("==========================================")

    if total_shortage:
        print("Production Status: INSUFFICIENT MATERIALS")
    else:
        print("Production Status: MATERIALS AVAILABLE")


def complete_production(production_quantity):

    print("PRODUCTION COMPLETION")
    print("==========================================")

    # Check material availability
    for material, quantity_per_product in bill_of_materials.items():

        required_quantity = quantity_per_product * production_quantity
        available_quantity = materials.get(material, 0)

        if available_quantity < required_quantity:

            print("Production cannot be completed!")
            print("Insufficient material:", material)
            print("Required:", required_quantity)
            print("Available:", available_quantity)
            return

    
    for material, quantity_per_product in bill_of_materials.items():

        used_quantity = quantity_per_product * production_quantity
        materials[material] -= used_quantity

    print("Production completed successfully!")
    print("Produced Quantity:", production_quantity)

    print("UPDATED MATERIAL STOCK")
    print("------------------------------")

    for material, quantity in materials.items():
        print(material, ":", quantity)
