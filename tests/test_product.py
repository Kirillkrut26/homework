import pytest

from src.classes import Product, BaseProduct


@pytest.fixture()
def iphone():
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture()
def samsung_product():
    return {
        "name": "Samsung",
        "description": "Норм телефон",
        "price": 50000.0,
        "quantity": 5,
    }


def test_Product(iphone, samsung_product):
    assert iphone.name == "Iphone 15"
    assert iphone.description == "512GB, Gray space"
    assert iphone.price == 210000.0
    assert iphone.quantity == 8

    samsung = Product.new_product(samsung_product)
    assert samsung.name == "Samsung"
    assert samsung.description == "Норм телефон"
    assert samsung.price == 50000.0
    assert samsung.quantity == 5

    samsung.price = 100000.0
    assert samsung.price == 100000.0
    samsung.price = -100000.0
    assert samsung.price == 100000.0

    assert str(iphone) == "Iphone 15, 210000.0 руб. Остаток: 8 шт."
    assert str(samsung) == "Samsung, 100000.0 руб. Остаток: 5 шт."

    assert samsung + iphone == 2180000.0
    with pytest.raises(TypeError):
        assert iphone + "3313"

def test_zero_quantity():
    with pytest.raises(ValueError):
        Product("test", "descriptions", 1000, 0)

    with pytest.raises(ValueError):
        Product("test", "descriptions", 1000, -100)



def test_base_product():
    with pytest.raises(TypeError):
        BaseProduct()


def test_print_mixing(capsys):
    Product("Тест", "Описание", 100.0, 5)
    captured = capsys.readouterr()
    assert captured.out.strip() == "Product('Тест', 'Описание', 100.0, 5)"


