from bom import bom, display_bom


def test_bom_is_available():
    assert len(bom) == 3


def test_all_bicycle_products_have_bom():
    assert set(bom) == {"Mountain Bicycle", "Road Bicycle", "City Bicycle"}


def test_each_bom_has_required_materials():
    for required_materials in bom.values():
        assert "Bicycle Frame" in required_materials
        assert "Wheels" in required_materials
        assert all(quantity > 0 for quantity in required_materials.values())


def test_mountain_bicycle_frame_requirement():
    assert bom["Mountain Bicycle"]["Bicycle Frame"] == 1


def test_mountain_bicycle_wheel_requirement():
    assert bom["Mountain Bicycle"]["Wheels"] == 2


def test_bom_does_not_contain_unknown_product():
    assert "Electric Bicycle" not in bom


def test_display_bom(capsys):
    display_bom()
    output = capsys.readouterr().out
    assert "Mountain Bicycle" in output
    assert "Bicycle Frame" in output
    assert "Wheels" in output
    assert "Road Bicycle" in output
    assert "City Bicycle" in output
