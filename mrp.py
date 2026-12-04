
# Material Requirements Planning Calculation

from materials import materials
from products import bill_of_materials


# MRP Class
class MRP:

    # Constructor
    def __init__(self, materials, bill_of_materials):
        self.materials = materials
        self.bill_of_materials = bill_of_materials

    # Calculate Material Requirements
    def calculate_material_requirements(self, production_quantity):

        print("\nMATERIAL REQUIREMENTS REPORT")
        print("==========================================")
        print("Production Quantity:", production_quantity)

        total_shortage = False

        for material, quantity_per_product in self.bill_of_materials.items():

            required_quantity = quantity_per_product * production_quantity
            available_quantity = self.materials.get(material, 0)
            shortage = required_quantity - available_quantity

            print("\nMaterial:", material)
            print("Required Quantity:", required_quantity)
            print("Available Quantity:", available_quantity)

            if shortage > 0:
                print("Shortage:", shortage)
                total_shortage = True
            else:
                print("Shortage: 0")
                print("Extra Available:", abs(shortage))

        print("\n==========================================")

        if total_shortage:
            print("Production Status: INSUFFICIENT MATERIALS")
        else:
            print("Production Status: MATERIALS AVAILABLE")

    # Complete Production
    def complete_production(self, production_quantity):

        for material, quantity_per_product in self.bill_of_materials.items():

            required_quantity = quantity_per_product * production_quantity
            available_quantity = self.materials.get(material, 0)

            if required_quantity > available_quantity:
                print("\nProduction cannot be completed!")
                print("Insufficient materials:", material)
                return

        for material, quantity_per_product in self.bill_of_materials.items():

            required_quantity = quantity_per_product * production_quantity
            self.materials[material] -= required_quantity

        print("\nProduction completed successfully!")
        print("Material stock updated!")

        for material, quantity in self.materials.items():
            print(f"{material}: {quantity}")


# Create MRP Object
mrp = MRP(materials, bill_of_materials)


# Functions used by main.py
def calculate_material_requirements(production_quantity):
    mrp.calculate_material_requirements(production_quantity)


def complete_production(production_quantity):
    mrp.complete_production(production_quantity)
