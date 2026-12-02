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
        raise ValueError(f"{label} must be grater than zero.")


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
