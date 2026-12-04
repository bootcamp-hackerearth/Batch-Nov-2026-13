
from products import products
from materials import materials
from bom import bom


def test_mrp_products_available():
    assert len(products) > 0


def test_mrp_materials_available():
    assert len(materials) > 0


def test_mountain_bicycle_frame_requirement():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 5

    assert required == 5


def test_mountain_bicycle_wheel_requirement():
    required = bom["Mountain Bicycle"]["Wheels"] * 5

    assert required == 10


def test_available_stock_is_sufficient():
    required = 5

    available = materials[1].get_quantity()

    assert available >= required
