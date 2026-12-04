
from materials import materials, display_materials


def test_materials_are_available():
    assert len(materials) > 0


def test_bicycle_frame_exists():
    assert materials[1].name == "Bicycle Frame"


def test_bicycle_frame_quantity():
    assert materials[1].get_quantity() == 20


def test_display_materials(capsys):
    display_materials()

    output = capsys.readouterr()

    assert "Bicycle Frame" in output.out
    assert "Wheels" in output.out
    assert "Tyres" in output.out
