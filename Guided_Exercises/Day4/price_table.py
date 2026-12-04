products = [
    ("Laptop", 55000),
    ("Mobile", 20000),
    ("Headphones", 1500),
    ("Keyboard", 1200),
    ("Mouse", 800)
]

print("=" * 45)
print(f"{'Product':<20} {'Price (Rs.)':>15}")
print("=" * 45)

for product, price in products:
    print(f"{product:<20} {price:>15.2f}")

print("=" * 45)
