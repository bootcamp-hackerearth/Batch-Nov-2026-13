
# Material Management

from abc import ABC, abstractmethod


# Abstract Parent Class
class Material(ABC):

    def __init__(self, name, stock):
        self.name = name
        self.__stock = stock

    def get_stock(self):
        return self.__stock

    def add_stock(self, quantity):
        self.__stock += quantity

    @abstractmethod
    def get_material_type(self):
        pass

    def __str__(self):
        return f"{self.name}: {self.__stock} ({self.get_material_type()})"


# Child Class 1
class RawMaterial(Material):

    def __init__(self, name, stock):
        super().__init__(name, stock)

    def get_material_type(self):
        return "Raw Material"


# Child Class 2
class PackagingMaterial(Material):

    def __init__(self, name, stock):
        super().__init__(name, stock)

    def get_material_type(self):
        return "Packaging Material"


# Create Material Object
def create_material(name, stock):

    if name.lower() == "bottle label":
        return PackagingMaterial(name, stock)

    return RawMaterial(name, stock)


# Initial Material Stock
materials = {
    "Bottle Body": 80,
    "Bottle Cap": 120,
    "Bottle Label": 90
}


def view_materials():
    print("\nAVAILABLE MATERIALS")
    print("------------------------------")

    for name, quantity in materials.items():
        material = create_material(name, quantity)
        print(material)


def add_material():
    material_name = input("Enter material name: ").strip()

    if material_name == "":
        print("Material name cannot be empty!")
        return

    if material_name in materials:
        print("Material already exists!")
        return

    quantity_input = input("Enter available quantity: ").strip()

    if not quantity_input.isdigit():
        print("Please enter a valid positive number!")
        return

    material = create_material(material_name, int(quantity_input))
    materials[material_name] = material.get_stock()

    print("Material added successfully!")


def update_stock():
    view_materials()

    entered_name = input("\nEnter material name to update: ").strip()

    material_name = next(
        (name for name in materials if name.lower() == entered_name.lower()),
        None
    )

    if material_name is None:
        print("Material not found!")
        return

    quantity_input = input("Enter received stock quantity: ").strip()

    if not quantity_input.isdigit():
        print("Please enter a valid positive number!")
        return

    material = create_material(material_name, materials[material_name])
    material.add_stock(int(quantity_input))

    materials[material_name] = material.get_stock()

    print("Stock added successfully!")
    print("New available stock:", material.get_stock())


def material_menu():

    while True:
        print("\nMATERIAL MANAGEMENT")
        print("------------------------------")
        print("1. View Materials")
        print("2. Add Material")
        print("3. Update Stock")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_materials()

        elif choice == "2":
            add_material()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")
