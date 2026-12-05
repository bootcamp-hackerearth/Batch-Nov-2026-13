class Material:

    def __init__(self, name, quantity):
        self.name = name
        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def add_stock(self, quantity):
        self.__quantity += quantity

    def deduct_stock(self, quantity):
        self.__quantity -= quantity


class MaterialManager:

    def __init__(self):
        self.materials = {
            "Wooden Seat": Material("Wooden Seat", 20),
            "Wooden Legs": Material("Wooden Legs", 60),
            "Screws": Material("Screws", 300)
        }

    def view_materials(self):
        print("\nAVAILABLE MATERIALS")
        print("------------------------------")

        for material in self.materials.values():
            print(material.name, ":", material.quantity)

    
def add_material(self):
    name = input("Enter material name: ").strip()

    if not name:
        print("Material name cannot be empty!")
        return

    try:
        quantity_input = input("Enter quantity: ").strip()

        if not quantity_input.isdigit():
            print("Please enter a valid positive number!")
            return

        quantity = int(quantity_input)

        if quantity == 0:
            print("Quantity must be greater than zero!")
            return

        if name in self.materials:
            self.materials[name].add_stock(quantity)
        else:
            self.materials[name] = Material(name, quantity)

        print("Material added successfully!")

    except ValueError:
        print("Please enter a valid quantity!")


    def update_stock(self):
        self.view_materials()

        name = input("\nEnter material name: ").strip()

        if name not in self.materials:
            print("Material not found!")
            return

        try:
            quantity = int(input("Enter quantity to add: "))

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                return

            self.materials[name].add_stock(quantity)
            print("Stock updated successfully!")

        except ValueError:
            print("Please enter a valid quantity!")

    def get_material(self, name):
        return self.materials.get(name)
