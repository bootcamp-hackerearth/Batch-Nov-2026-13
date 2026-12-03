from bom import bom, display_bom


def test_bom_is_available():
    assert len(bom) > 0


def test_mountain_bicycle_bom():
    assert "Mountain Bicycle" in bom


def test_bicycle_frame_requirement():
    assert bom["Mountain Bicycle"]["Bicycle Frame"] == 1


def test_wheel_requirement():
    assert bom["Mountain Bicycle"]["Wheels"] == 2


def test_display_bom(capsys):
    display_bom()

    output = capsys.readouterr()

    assert "Mountain Bicycle" in output.out
    assert "Bicycle Frame" in output.out
    assert "Wheels" in output.out