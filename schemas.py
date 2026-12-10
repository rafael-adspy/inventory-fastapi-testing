from decimal import Decimal
from pydantic import BaseModel, Field
from models import(
    NAME_MAX_LENGTH,
    NAME_MIN_LENGTH,
    PRICE_MAX_DIGITS,
    PRICE_DECIMAL_PLACES,
    Category
)


class ProductCreate(BaseModel):
    name: str = Field(
        min_length=NAME_MIN_LENGTH,
        max_length=NAME_MAX_LENGTH,
    )
    category: Category
    price: Decimal = Field(
        max_digits=PRICE_MAX_DIGITS,
        decimal_places=PRICE_DECIMAL_PLACES,
        gt=0,
    )
    inventory: int = Field(ge=0)


class ProductUpdate(BaseModel):
    name: str = Field(
        min_length=NAME_MIN_LENGTH,
        max_length=NAME_MAX_LENGTH,
    )
    category: Category
    price: Decimal = Field(
        max_digits=PRICE_MAX_DIGITS,
        decimal_places=PRICE_DECIMAL_PLACES,
        gt=0,
    )
    inventory: int = Field(ge=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    category: Category
    price: Decimal
    inventory: int