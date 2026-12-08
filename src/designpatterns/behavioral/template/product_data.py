from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ProductData:
    name: str
    price: Decimal
