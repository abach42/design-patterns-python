from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Purchase:
    purpose: str
    amount: Decimal
