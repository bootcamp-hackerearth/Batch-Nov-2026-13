from products import products, display_products


def test_products_are_available():
    assert len(products) == 3


def test_expected_bicycle_products_exist():
    assert products[1].name == "Mountain Bicycle"
    assert products[2].name == "Road Bicycle"
    assert products[3].name == "City Bicycle"


def test_mountain_bicycle_price():
    assert products[1].price == 12000


def test_all_product_prices_are_positive():
    assert all(product.price > 0 for product in products.values())


def test_product_ids_are_positive():
    assert all(product_id > 0 for product_id in products)


def test_unknown_product_id_is_not_present():
    assert 999 not in products


def test_display_products(capsys):
    display_products()
    output = capsys.readouterr().out
    assert "Mountain Bicycle" in output
    assert "Road Bicycle" in output
    assert "City Bicycle" in output
