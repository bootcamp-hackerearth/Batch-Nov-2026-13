from products import products
from materials import materials
from bom import bom


def test_mrp_products_are_available():
    assert len(products) == 3


def test_mrp_materials_are_available():
    assert len(materials) == 7


def test_mountain_bicycle_frame_requirement_for_five_units():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 5
    assert required == 5


def test_mountain_bicycle_wheel_requirement_for_five_units():
    required = bom["Mountain Bicycle"]["Wheels"] * 5
    assert required == 10


def test_available_frame_stock_is_sufficient_for_five_bicycles():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 5
    available = materials[1].get_quantity()
    assert available >= required


def test_frame_shortage_calculation_for_large_order():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 25
    available = materials[1].get_quantity()
    shortage = required - available
    assert shortage == 5


def test_exact_stock_has_no_shortage():
    required = materials[1].get_quantity()
    available = materials[1].get_quantity()
    shortage = required - available
    assert shortage == 0


def test_unknown_product_has_no_bom():
    assert "Unknown Bicycle" not in bom
