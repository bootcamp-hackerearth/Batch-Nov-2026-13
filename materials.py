
# Store bicycle raw materials

materials = {
    1: {"name": "Bicycle Frame", "quantity": 20, "price": 1500},
    2: {"name": "Wheels", "quantity": 40, "price": 800},
    3: {"name": "Tyres", "quantity": 40, "price": 500},
    4: {"name": "Handlebar", "quantity": 20, "price": 300},
    5: {"name": "Seat", "quantity": 20, "price": 400},
    6: {"name": "Brake Set", "quantity": 20, "price": 600},
    7: {"name": "Chain", "quantity": 20, "price": 250}
}


def display_materials():
    print("\n--- AVAILABLE RAW MATERIALS ---")

    for material_id, material in materials.items():
        print(
            material_id,
            material["name"],
            "| Quantity:", material["quantity"],
            "| Price:", material["price"]
        )


def add_material():
    name = input("Enter material name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    new_id = max(materials.keys()) + 1

    materials[new_id] = {
        "name": name,
        "quantity": quantity,
        "price": price
    }

    print("Material added successfully!")
