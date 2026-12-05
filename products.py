class Product:

    def __init__(self, name, bill_of_materials):
        self.name = name
        self.bill_of_materials = bill_of_materials

    def view_product(self):
        print("\nPRODUCT DETAILS")
        print("------------------------------")
        print("Product Name:", self.name)

    def view_bom(self):
        print("\nBILL OF MATERIALS")
        print("------------------------------")
        print("Product:", self.name)

        for material, quantity in self.bill_of_materials.items():
            print(material, ":", quantity, "per chair")


class ProductManager:

    def __init__(self):
        self.products = {
            "Wooden Chair": Product(
                "Wooden Chair",
                {
                    "Wooden Seat": 1,
                    "Wooden Legs": 4,
                    "Screws": 16
                }
            )
        }

    def view_product(self):
        for product in self.products.values():
            product.view_product()

    def view_bom(self):
        for product in self.products.values():
            product.view_bom()

    def get_product(self, name):
        return self.products.get(name)
