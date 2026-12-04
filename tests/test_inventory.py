
from materials import materials
from inventory import display_inventory


def test_inventory_has_materials():
    assert len(materials) > 0


def test_inventory_bicycle_frame_quantity():
    assert materials[1].get_quantity() == 20


def test_inventory_wheels_quantity():
    assert materials[2].get_quantity() == 40


def test_display_inventory(capsys):
    display_inventory()

    output = capsys.readouterr()

    assert "Bicycle Frame" in output.out
    assert "Available Stock" in output.out
    assert "Wheels" in output.out
