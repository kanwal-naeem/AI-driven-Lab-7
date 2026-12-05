
import pytest
from app.inventory import add_stock, remove_stock, low_stock


@pytest.mark.core
def test_add_new_item():
    stock = {}
    add_stock(stock, "Laptop", 10)
    assert stock["Laptop"] == 10


@pytest.mark.core
def test_add_existing_item():
    stock = {"Laptop": 5}
    add_stock(stock, "Laptop", 3)
    assert stock["Laptop"] == 8


@pytest.mark.core
def test_remove_stock():
    stock = {"Laptop": 10}
    remove_stock(stock, "Laptop", 4)
    assert stock["Laptop"] == 6


@pytest.mark.core
def test_remove_exact_stock():
    stock = {"Laptop": 5}
    remove_stock(stock, "Laptop", 5)
    assert stock["Laptop"] == 0


def test_remove_more_than_available():
    stock = {"Laptop": 3}

    with pytest.raises(ValueError):
        remove_stock(stock, "Laptop", 5)


def test_low_stock():
    stock = {"Laptop": 10, "Mouse": 2, "Keyboard": 4}

    result = low_stock(stock, 5)

    assert result == {"Mouse": 2, "Keyboard": 4}


def test_invalid_quantity():
    stock = {"Laptop": 5}

    with pytest.raises(ValueError):
        add_stock(stock, "Laptop", 0)
