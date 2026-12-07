from decimal import Decimal

from .decorator import Decorator


class SoyDecorator(Decorator):
    def calculate_price(self) -> Decimal:
        return self._component.calculate_price() + Decimal("3.29")
