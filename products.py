product_name = "Wooden Chair"

bill_of_materials = {
    "Wooden Seat": 1,
    "Wooden Legs": 4,
    "Screws": 16
}


def view_product():
    print("PRODUCT DETAILS")
    print("------------------------------")
    print("Product Name:", product_name)


def view_bom():
    print("BILL OF MATERIALS (BOM)")
    print("------------------------------")
    print("Product:", product_name)
    print("Required Materials:")

    for material, quantity in bill_of_materials.items():
        print(f"{material}: {quantity} per chair")