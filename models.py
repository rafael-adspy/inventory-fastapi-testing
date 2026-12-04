from decimal import Decimal
from enum import Enum

NAME_MIN_LENGTH = 3
NAME_MAX_LENGTH = 100
PRICE_MAX_DIGITS = 10
PRICE_DECIMAL_PLACES = 2

class Category(str, Enum):
    CONSTRUCTION = "Construction"
    PAINT = "Paint"

def _require_int(value: object, label: str) -> None:
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{label} must be an integer.")


def _require_positive_int(value: int, label: str) -> None:
    _require_int(value, label)
    if value <= 0:
        raise ValueError(f"{label} must be greater than zero.")


def _require_decimal_positive(value: Decimal, label: str) -> None:
    if not isinstance(value, Decimal):
        raise TypeError(f"{label} must be a Decimal.")
    if not value.is_finite() or value <= 0:
        raise ValueError(f"{label} must be greater than zero.")


class Product:
    """A stock product. Every assignment is validated."""

    def __init__(
        self,
        name: str,
        category: Category | str,
        price: Decimal,
        inventory: int,
        product_id: int | None = None,
    ):
        self.name = name
        self.category = category
        self.price = price
        self.inventory = inventory
        self._product_id = product_id


    def __repr__(self) -> str:
        return (
            f"Product(name={self.name!r}, category={self.category.value!r}, "
            f"price={self.price}, inventory={self.inventory}, "
            f"id={self.product_id!r})"
        )


    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("Name must be a string.")
        value = value.strip()
        if not NAME_MIN_LENGTH <= len(value) <= NAME_MAX_LENGTH:
            raise ValueError(
                f"Name must have between {NAME_MIN_LENGTH} "
                f"and {NAME_MAX_LENGTH} characters."
            )
        self._name = value


    @property
    def category(self) -> Category:
        return self._category

    @category.setter
    def category(self, value: Category | str) -> None:
        try:
            self._category = Category(value)
        except ValueError:
            raise ValueError(f"Invalid category: {value!r}.") from None

    @property
    def price(self) -> Decimal:
        return self._price

    @price.setter
    def price(self, value: Decimal) -> None:
        _require_decimal_positive(value, "Price")
        _, digits, exponent = value.as_tuple()
        if isinstance(exponent, int) and exponent < -PRICE_DECIMAL_PLACES:
            raise ValueError(
                f"Price cannot have more than {PRICE_DECIMAL_PLACES} decimal places."
            )
        if len(digits) > PRICE_MAX_DIGITS:
            raise ValueError(
                f"Price cannot have more than {PRICE_MAX_DIGITS} digits."
            )
        self._price = value


    @property
    def inventory(self) -> int:
        return self._inventory

    @inventory.setter
    def inventory(self, value: int) -> None:
        _require_int(value, "Inventory")
        if value < 0:
            raise ValueError("Inventory cannot be negative.")
        self._inventory = value

    @property
    def product_id(self) -> int | None:
        return self._product_id

    def increase_price(self, amount: Decimal) -> None:
        _require_decimal_positive(amount, "Amount")
        self.price += amount

    def decrease_price(self, amount: Decimal) -> None:
        _require_decimal_positive(amount, "Amount")
        self.price -= amount

    def increase_inventory(self, quantity: int) -> None:
        _require_positive_int(quantity, "Quantity")
        self.inventory += quantity

    def decrease_inventory(self, quantity: int) -> None:
        _require_positive_int(quantity, "Quantity")
        if quantity > self.inventory:
            raise ValueError(
                f"Insufficient inventory: requested {quantity}, "
                f"available {self.inventory}"
            )
        self.inventory -= quantity