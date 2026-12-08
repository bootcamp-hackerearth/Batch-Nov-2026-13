
products = [
    ("Laptop", 2, 45000),
    ("Mouse", 3, 500),
    ("Keyboard", 2, 1200),
    ("Monitor", 1, 12000)
]

print(f"{'Product':<15}{'Quantity':<12}{'Price':<12}{'Total':<12}")
print("-" * 51)

for name, quantity, price in products:
    total = quantity * price
    print(f"{name:<15}{quantity:<12}{price:<12.2f}{total:<12.2f}")
