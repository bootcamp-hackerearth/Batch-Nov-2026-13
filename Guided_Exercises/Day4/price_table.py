# Price Table Formatting

items = [
    ("Laptop", 55000),
    ("Mouse", 750),
    ("Keyboard", 1500),
    ("Monitor", 12000),
    ("Headphones", 2500)
]

print("-" * 45)
print(f"{'Item':<20}{'Price':>15}")
print("-" * 45)

for item, price in items:
    print(f"{item:<20}₹{price:>14,.2f}")

print("-" * 45)