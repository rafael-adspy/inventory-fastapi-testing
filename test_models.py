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

@pytest.mark.parametrize(
    "invalid_inventory",
    [
        1.5,
        "10",
        None,
        True,
        False,
    ],
)
def test_inventory_integer(invalid_inventory):
    with pytest.raises(TypeError, match="Inventory must be an integer."):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=Decimal("35.5"),
            inventory=invalid_inventory  #type: ignore
        )

def test_inventory_can_be_zero():
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=0
    )
    assert product.inventory == 0

def test_inventory_cannot_be_negative():
    with pytest.raises(
        ValueError,
        match="Inventory cannot be negative."
    ):
        Product(
            name="Cement 50kg",
            category="Construction",
            price=Decimal("35.5"),
            inventory=-1
        )

def test_increase_price():
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    product.increase_price(Decimal("5.0"))
    assert product.price == Decimal("40.5")


def test_decrease_price():
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    product.decrease_price(Decimal("5"))
    assert product.price == Decimal("30.5")


@pytest.mark.parametrize(
    "amount",
    [
        Decimal("0"),
        Decimal("-1"),
    ],
)
def test_increase_price_positive_amount(amount):
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=70
    )
    with pytest.raises(
        ValueError,
        match="Amount must be greater than zero."
    ):
        product.increase_price(amount)


@pytest.mark.parametrize(
    "amount",
    [
        Decimal("0"),
        Decimal("-1"),
    ],
)
def test_decrease_price_positive_amount(amount):
    product = Product(
        name="Cement 25kg",
        category="Construction",
        price=Decimal("24.9"),
        inventory=40
    )
    with pytest.raises(
        ValueError,
        match="Amount must be greater than zero."
    ):
        product.decrease_price(amount)


def test_decrease_price_cannot_be_negative():
    product = Product(
        name="Paint Red 20L",
        category="Paint",
        price=Decimal("149.9"),
        inventory=10
    )
    with pytest.raises(
        ValueError,
        match="Price must be greater than zero."
    ):
        product.decrease_price(Decimal("159.9"))

def test_increase_inventory():
    product = Product(
        name="Paint Black 5L",
        category="Paint",
        price=Decimal("19.9"),
        inventory=8
    )
    product.increase_inventory(2)
    assert product.inventory == 10


def test_decrease_inventory():
    product = Product(
        name="Cement 25kg",
        category="Construction",
        price=Decimal("24.9"),
        inventory=15
    )
    product.decrease_inventory(5)
    assert product.inventory == 10


@pytest.mark.parametrize(
    "quantity",
    [
        0,
        -1,
        -10,
        1.0,
        "1",
        True
    ],
)
def test_increase_inventory_positive_quantity(quantity):
    product = Product(
        name="Cement 50kg",
        category="Construction",
        price=Decimal("35.5"),
        inventory=10,
    )
    with pytest.raises(
            (TypeError, ValueError),
    ):
        product.increase_inventory(quantity)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "quantity",
    [
        0,
        -1,
        -10,
        1.0,
        "1",
        True,
    ],
)
def test_decrease_inventory_positive_quantity(quantity):
    product = Product(
        name="Cement 25kg",
        category="Construction",
        price=Decimal("24.9"),
        inventory=20,
    )
    with pytest.raises(
            (TypeError, ValueError),
    ):
        product.decrease_inventory(quantity)  # type: ignore[arg-type]


def test_decrease_inventory_exceeds_stock():
    product = Product(
        name="Cement",
        category="Construction",
        price=Decimal("25.00"),
        inventory=10,
    )

    with pytest.raises(
        ValueError,
        match="Insufficient inventory",
    ):
        product.decrease_inventory(11)


def test_decrease_inventory_can_remove_all_stock():
    product = Product(
        name="Cement",
        category="Construction",
        price=Decimal("25.00"),
        inventory=10,
    )

    product.decrease_inventory(10)

    assert product.inventory == 0


def test_product_repr():
    product = Product(
        name="Cement",
        category="Construction",
        price=Decimal("25.00"),
        inventory=10,
        product_id=1,
    )

    assert repr(product) == (
        "Product(name='Cement', category='Construction', "
        "price=25.00, inventory=10, id=1)"
    )