class MRP:

    def __init__(self, material_manager, product_manager):
        self.material_manager = material_manager
        self.product_manager = product_manager

    def calculate_material_requirements(self, production_quantity):

        product = self.product_manager.get_product("Wooden Chair")

        print("\nMATERIAL REQUIREMENTS REPORT")
        print("==========================================")
        print("Production Quantity:", production_quantity)

        total_shortage = False

        for material, quantity_per_product in product.bill_of_materials.items():

            required_quantity = quantity_per_product * production_quantity

            stock = self.material_manager.get_material(material)

            available_quantity = stock.quantity if stock else 0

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

        print("==========================================")

        if total_shortage:
            print("Production Status: INSUFFICIENT MATERIALS")
        else:
            print("Production Status: MATERIALS AVAILABLE")

    def complete_production(self, production_quantity):

        product = self.product_manager.get_product("Wooden Chair")

        print("\nPRODUCTION COMPLETION")
        print("==========================================")

        # Check all materials before deduction
        for material, quantity_per_product in product.bill_of_materials.items():

            required_quantity = quantity_per_product * production_quantity

            stock = self.material_manager.get_material(material)

            available_quantity = stock.quantity if stock else 0

            if required_quantity > available_quantity:
                print("Production cannot be completed!")
                print("Insufficient material:", material)
                print("Required:", required_quantity)
                print("Available:", available_quantity)
                return

        for material, quantity_per_product in product.bill_of_materials.items():

            used_quantity = quantity_per_product * production_quantity

            stock = self.material_manager.get_material(material)

            stock.deduct_stock(used_quantity)

        print("Production completed successfully!")
        print("Produced Quantity:", production_quantity)

        print("\nUPDATED MATERIAL STOCK")
        print("------------------------------")

        self.material_manager.view_materials()
