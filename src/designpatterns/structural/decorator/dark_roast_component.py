from decimal import Decimal

from .component import Component


class DarkRoastComponent(Component):
    def calculate_price(self) -> Decimal:
        return Decimal("4.49")
