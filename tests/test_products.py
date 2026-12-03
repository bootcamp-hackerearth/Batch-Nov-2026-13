from products import products, display_products


def test_products_are_available():
    assert len(products) > 0


def test_mountain_bicycle_exists():
    assert products[1]["name"] == "Mountain Bicycle"


def test_mountain_bicycle_price():
    assert products[1]["price"] == 12000


def test_display_products(capsys):
    display_products()

    output = capsys.readouterr()

    assert "Mountain Bicycle" in output.out
    assert "Road Bicycle" in output.out
    assert "City Bicycle" in output.out