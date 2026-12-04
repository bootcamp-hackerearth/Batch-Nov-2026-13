inventory = []


inventory.append({"name": "Pen", "quantity": 10, "price": 5})
inventory.append({"name": "Book", "quantity": 20, "price": 50})


print("Inventory:", inventory)


for item in inventory:
    if item["name"] == "Pen":
        print("Found:", item)

inventory[0]["quantity"] = 15
print("After update:", inventory)


inventory.remove(inventory[1])
print("After delete:", inventory)