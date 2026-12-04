
from models import RawMaterial


materials = {
    1: RawMaterial("Bicycle Frame", 20, 1500),
    2: RawMaterial("Wheels", 40, 800),
    3: RawMaterial("Tyres", 40, 500),
    4: RawMaterial("Handlebar", 20, 300),
    5: RawMaterial("Seat", 20, 400),
    6: RawMaterial("Brake Set", 20, 600),
    7: RawMaterial("Chain", 20, 250)
}


def display_materials():
    print("\n--- AVAILABLE RAW MATERIALS ---")

    for material_id, material in materials.items():
        print(material_id, material)


def add_material():
    name = input("Enter material name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    new_id = max(materials.keys()) + 1

    materials[new_id] = RawMaterial(name, quantity, price)

    print("Material added successfully!")
