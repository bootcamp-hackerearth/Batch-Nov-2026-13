
# Product Management


class Product:

    def __init__(self, name, bill_of_materials):
        self.name = name
        self.bill_of_materials = bill_of_materials

    def __str__(self):
        return f"Product Name: {self.name}"

    def view_product(self):
        print("\nPRODUCT DETAILS")
        print("------------------------------")
        print(self)

    def view_bom(self):
        print("\nBILL OF MATERIALS (BOM)")
        print("------------------------------")
        print("Product:", self.name)
        print("Required Materials:")

        for material, quantity in self.bill_of_materials.items():
            print(f"{material}: {quantity} per bottle")


# Create Product Object
product = Product(
    "Water Bottle",
    {
        "Bottle Body": 1,
        "Bottle Cap": 1,
        "Bottle Label": 1
    }
)

# Make BOM available for mrp.py
bill_of_materials = product.bill_of_materials


def view_product():
    product.view_product()


def view_bom():
    product.view_bom()
