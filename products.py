
from models import Product


products = {
    1: Product("Mountain Bicycle", 12000),
    2: Product("Road Bicycle", 15000),
    3: Product("City Bicycle", 10000)
}


def display_products():
    print("\n--- AVAILABLE BICYCLE PRODUCTS ---")

    for product_id, product in products.items():
        print(product_id, product)


def add_product():
    name = input("Enter bicycle name: ")
    price = float(input("Enter bicycle price: "))

    new_id = max(products.keys()) + 1

    products[new_id] = Product(name, price)

    print("Product added successfully!")
