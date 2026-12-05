import pytest
from decimal import Decimal
from models import(
    Category,
    Product
)

def test_create_product():
    product = Product(
        "Cement 50kg",
        Category.CONSTRUCTION,
        Decimal("35.5"),
        70
    )
    assert product.product_id is None
    assert product.name == "Cement 50kg"
    assert product.category == Category.CONSTRUCTION
    assert  product.inventory == 70


def test_product_accept_category_string():
    product = Product(
        name="Construction",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    assert product.category == Category.CONSTRUCTION


def test_product_with_product_id():
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70,
        product_id=1
    )
    assert product.product_id == 1


def test_name_is_strip():
    product = Product(
        name=" Cement 50kg ",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
            )
    assert product.name == "Cement 50kg"