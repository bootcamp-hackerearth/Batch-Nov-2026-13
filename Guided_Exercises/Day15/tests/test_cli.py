import pytest
from cli_app import add_numbers, divide_numbers


@pytest.fixture
def sample_numbers():
    return 10, 5


def test_addition(sample_numbers):
    a, b = sample_numbers
    assert add_numbers(a, b) == 15


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (20, 4, 5),
    (15, 3, 5)
])
def test_division(a, b, expected):
    assert divide_numbers(a, b) == expected


def test_division_by_zero():
    with pytest.raises(ValueError):
        divide_numbers(10, 0)