
# Store finished bicycle products

products = {
    1: {
        "name": "Mountain Bicycle",
        "price": 12000
    },
    2: {
        "name": "Road Bicycle",
        "price": 15000
    },
    3: {
        "name": "City Bicycle",
        "price": 10000
    }
}


def display_products():
    print("\n--- AVAILABLE BICYCLE PRODUCTS ---")

    for product_id, product in products.items():
        print(
            product_id,
            product["name"],
            "| Price:", product["price"]
        )


def add_product():
    name = input("Enter bicycle name: ")
    price = float(input("Enter bicycle price: "))

    new_id = max(products.keys()) + 1

    products[new_id] = {
        "name": name,
        "price": price
    }

    print("Product added successfully!")
