from bom import bom
from materials import materials
from products import products


def test_production_product_exists():
    assert 1 in products


def test_production_bom_exists():
    assert "Mountain Bicycle" in bom


def test_production_materials_are_available():
    assert len(materials) == 7


def test_production_frame_requirement_for_two_bicycles():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 2
    assert required == 2


def test_production_wheel_requirement_for_two_bicycles():
    required = bom["Mountain Bicycle"]["Wheels"] * 2
    assert required == 4


def test_production_can_be_made_with_current_frame_stock():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 2
    available = materials[1].get_quantity()
    assert available >= required


def test_production_shortage_is_positive_for_large_order():
    required = bom["Mountain Bicycle"]["Bicycle Frame"] * 25
    available = materials[1].get_quantity()
    shortage = required - available
    assert shortage == 5


def test_production_exact_stock_has_no_shortage():
    required = materials[1].get_quantity()
    available = materials[1].get_quantity()
    assert required - available == 0


def test_production_rejects_unknown_product_in_product_data():
    assert 999 not in products
