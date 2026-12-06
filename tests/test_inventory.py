from materials import materials
from inventory import display_inventory


def test_inventory_has_all_seven_materials():
    assert len(materials) == 7


def test_inventory_material_ids_are_positive():
    assert all(material_id > 0 for material_id in materials)


def test_inventory_quantities_are_not_negative():
    assert all(material.get_quantity() >= 0 for material in materials.values())


def test_inventory_bicycle_frame_quantity():
    assert materials[1].get_quantity() == 20


def test_inventory_wheels_quantity():
    assert materials[2].get_quantity() == 40


def test_inventory_has_no_unknown_material_id():
    assert 999 not in materials


def test_display_inventory(capsys):
    display_inventory()
    output = capsys.readouterr().out
    assert "Bicycle Frame" in output
    assert "Available Stock" in output
    assert "Wheels" in output
