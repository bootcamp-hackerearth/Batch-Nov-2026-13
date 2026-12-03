
# Bill of Materials for one bicycle

bom = {
    "Mountain Bicycle": {
        "Bicycle Frame": 1,
        "Wheels": 2,
        "Tyres": 2,
        "Handlebar": 1,
        "Seat": 1,
        "Brake Set": 1,
        "Chain": 1
    },

    "Road Bicycle": {
        "Bicycle Frame": 1,
        "Wheels": 2,
        "Tyres": 2,
        "Handlebar": 1,
        "Seat": 1,
        "Brake Set": 1,
        "Chain": 1
    },

    "City Bicycle": {
        "Bicycle Frame": 1,
        "Wheels": 2,
        "Tyres": 2,
        "Handlebar": 1,
        "Seat": 1,
        "Brake Set": 1,
        "Chain": 1
    }
}


def display_bom():
    print("\n--- BILL OF MATERIALS ---")

    for product, materials in bom.items():
        print("\nProduct:", product)

        for material, quantity in materials.items():
            print(material, ":", quantity)
