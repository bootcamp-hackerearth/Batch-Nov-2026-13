products = [
    ("Notebook", 50),
    ("Pen", 10),
    ("Pencil", 5),
    ("Eraser", 3)
]

print(f"{'Product':<15}{'Price':>10}")
print("-" * 25)

for name, price in products:
    print(f"{name:<15}₹{price:>9.2f}")