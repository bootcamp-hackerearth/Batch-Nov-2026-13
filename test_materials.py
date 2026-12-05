from materials import Material

def test_add_stock():
    material = Material("Plastic", 10)

    material.add_stock(5)

    assert material.quantity == 15

def test_deduct_stock():
    material = Material("Plastic", 10)

    material.deduct_stock(3)

    assert material.quantity == 7