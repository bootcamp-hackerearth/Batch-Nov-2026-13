from models import Material, RawMaterial, Product


def test_material_creation():
    material = Material("Frame", 20, 1500)
    assert material.name == "Frame"
    assert material.get_quantity() == 20
    assert material.price == 1500


def test_add_stock():
    material = Material("Frame", 20, 1500)
    material.add_stock(5)
    assert material.get_quantity() == 25


def test_add_stock_one_unit():
    material = Material("Frame", 0, 1500)
    material.add_stock(1)
    assert material.get_quantity() == 1


def test_add_zero_stock_is_rejected():
    material = Material("Frame", 20, 1500)
    try:
        material.add_stock(0)
        assert False
    except ValueError:
        assert material.get_quantity() == 20


def test_add_negative_stock_is_rejected():
    material = Material("Frame", 20, 1500)
    try:
        material.add_stock(-5)
        assert False
    except ValueError:
        assert material.get_quantity() == 20


def test_deduct_stock():
    material = Material("Frame", 20, 1500)
    material.deduct_stock(5)
    assert material.get_quantity() == 15


def test_deduct_exact_available_stock():
    material = Material("Frame", 5, 1500)
    material.deduct_stock(5)
    assert material.get_quantity() == 0


def test_deduct_zero_stock_is_rejected():
    material = Material("Frame", 20, 1500)
    try:
        material.deduct_stock(0)
        assert False
    except ValueError:
        assert material.get_quantity() == 20


def test_deduct_negative_stock_is_rejected():
    material = Material("Frame", 20, 1500)
    try:
        material.deduct_stock(-5)
        assert False
    except ValueError:
        assert material.get_quantity() == 20


def test_deduct_insufficient_stock_is_rejected():
    material = Material("Frame", 5, 1500)
    try:
        material.deduct_stock(10)
        assert False
    except ValueError:
        assert material.get_quantity() == 5


def test_raw_material_inheritance_and_display():
    material = RawMaterial("Wheels", 40, 800)
    assert isinstance(material, Material)
    assert "Raw Material: Wheels" in material.display()
    assert "Quantity: 40" in material.display()


def test_product_creation_and_display():
    product = Product("Mountain Bicycle", 12000)
    assert product.name == "Mountain Bicycle"
    assert product.price == 12000
    assert product.display() == "Mountain Bicycle | Price: 12000"


def test_string_representation():
    product = Product("Mountain Bicycle", 12000)
    assert str(product) == "Mountain Bicycle | Price: 12000"


def test_material_string_representation():
    material = Material("Frame", 20, 1500)
    assert str(material) == "Frame | Quantity: 20 | Price: 1500"
