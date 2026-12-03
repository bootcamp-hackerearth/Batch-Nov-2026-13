from bom import bom
from materials import materials
from products import products


def test_production_product_exists():
    assert 1 in products


def test_production_bom_exists():
    assert "Mountain Bicycle" in bom


def test_production_materials_available():
    assert len(materials) > 0


def test_production_frame_requirement():
    quantity = 2

    required = bom["Mountain Bicycle"]["Bicycle Frame"] * quantity

    assert required == 2


def test_production_wheel_requirement():
    quantity = 2

    required = bom["Mountain Bicycle"]["Wheels"] * quantity

    assert required == 4