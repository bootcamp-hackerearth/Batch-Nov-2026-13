from materials import materials, display_materials


def test_materials_are_available():
    assert len(materials) == 7


def test_material_ids_are_unique():
    assert len(materials) == len(set(materials.keys()))


def test_bicycle_frame_details():
    assert materials[1].name == "Bicycle Frame"
    assert materials[1].get_quantity() == 20
    assert materials[1].price == 1500


def test_all_material_quantities_are_non_negative():
    assert all(material.get_quantity() >= 0 for material in materials.values())


def test_all_material_prices_are_positive():
    assert all(material.price > 0 for material in materials.values())


def test_unknown_material_id_is_not_present():
    assert 999 not in materials


def test_display_materials(capsys):
    display_materials()
    output = capsys.readouterr().out
    assert "Bicycle Frame" in output
    assert "Wheels" in output
    assert "Tyres" in output
    assert "Brake Set" in output
