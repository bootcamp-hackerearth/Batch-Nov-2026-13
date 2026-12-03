from bom import bom
from products import products
from materials import materials


def test_mrp_products_available():
    assert len(products) > 0


def test_mrp_materials_available():
    assert len(materials) > 0


def test_mountain_bicycle_frame_requirement():
    quantity = 5

    required = bom["Mountain Bicycle"]["Bicycle Frame"] * quantity

    assert required == 5


def test_mountain_bicycle_wheel_requirement():
    quantity = 5

    required = bom["Mountain Bicycle"]["Wheels"] * quantity

    assert required == 10


def test_available_stock_is_sufficient():
    required = 5

    available = materials[1]["quantity"]

    assert available >= required
    