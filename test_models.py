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


@pytest.mark.parametrize(
    "invalid_name",
    [
        123,
        None,
        Decimal("35.5"),
        True,
    ],
)
def test_name_must_be_string(invalid_name):
    with pytest.raises(TypeError, match="Name must be a string."):
        Product(
            name=invalid_name,  #type: ignore
            category="Construction",
            price=Decimal("35.5"),
            inventory=70
        )

@pytest.mark.parametrize(
    "invalid_name",
    [
        "",
        "ab",
        "a" * 101,
        "   ",
    ],
)
def test_name_valid_length(invalid_name):
    with pytest.raises(ValueError, match="Name must have between 3 and 100 characters."):
        Product(
            name=invalid_name,
            category="Construction",
            price=Decimal("35.5"),
            inventory=70,
        )


def test_name_min_length():
    product = Product(
        name="abc",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    assert product.name == "abc"


def test_name_max_length():
    product = Product(
        name="a" * 100,
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    assert len(product.name) == 100


@pytest.mark.parametrize(
    "category",
    [
        "invalid",
        "Tools",
        "Hydraulic",
        "",
        None,
    ],
)
def test_invalid_category(category):
    with pytest.raises(ValueError, match="Invalid category."):
        Product(
            name="Cement 50kg",
            category=category,  #type: ignore
            price=Decimal("35.5"),
            inventory=70
        )


def test_category_converted_to_enum():
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    assert isinstance(product.category, Category)
    assert product.category == Category.CONSTRUCTION


@pytest.mark.parametrize(
    "invalid_price",
    [
        25,
        25.50,
        "25.50",
        None,
        True,
    ],
)
def test_price_must_be_decimal(invalid_price):
    with pytest.raises(TypeError, match="Price must be a Decimal."):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=invalid_price,  #type: ignore
            inventory=70
        )


@pytest.mark.parametrize(
    "invalid_price",
    [
        Decimal("0"),
        Decimal("-1"),
        Decimal("-35.5"),
    ],
)
def test_price_must_be_greater_than_zero(invalid_price):
    with pytest.raises(ValueError, match="Price must be greater than zero."):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=invalid_price,
            inventory=70
        )


@pytest.mark.parametrize(
    "invalid_price",
    [
        Decimal("10.001"),
        Decimal("10.123"),
        Decimal("99.999"),
    ],
)
def test_price_max_two_decimal_places(invalid_price):
    with pytest.raises(
        ValueError,
        match="Price cannot have more than 2 decimal places."
    ):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=invalid_price,
            inventory=70
        )


def test_price_max_ten_digits():
    with pytest.raises(
        ValueError,
        match="Price cannot have more than 10 digits."
    ):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=Decimal("12345678901.00"),
            inventory=70
        )

@pytest.mark.parametrize(
    "valid_price",
    [
        Decimal("0.01"),
        Decimal("10"),
        Decimal("10.00"),
        Decimal("11111111.11"),
    ],
)
def test_valid_prices(valid_price):
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=valid_price,
        inventory=70
    )
    assert product.price == valid_price

