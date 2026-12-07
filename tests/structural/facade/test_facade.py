from decimal import Decimal

import pytest

from designpatterns.structural.facade.inventory_manager import InventoryManager
from designpatterns.structural.facade.order_facade import OrderFacade, OrderFailedError
from designpatterns.structural.facade.payment_processor import PaymentProcessor


class OutOfStockInventory(InventoryManager):
    def check_stock(self, product: str, quantity: int) -> bool:  # noqa: ARG002
        return False


class DecliningPayment(PaymentProcessor):
    def process_payment(self, amount: Decimal) -> bool:  # noqa: ARG002
        return False


def test_order_runs_through_all_subsystems() -> None:
    result = OrderFacade().place_order("Laptop", 2, Decimal(2000))

    assert result == "Shipping 2 units of Laptop"


def test_order_fails_without_stock() -> None:
    facade = OrderFacade(inventory_manager=OutOfStockInventory())

    with pytest.raises(OrderFailedError, match="Not enough stock"):
        facade.place_order("Laptop", 2, Decimal(2000))


def test_order_fails_when_payment_is_declined() -> None:
    facade = OrderFacade(payment_processor=DecliningPayment())

    with pytest.raises(OrderFailedError, match="Payment declined"):
        facade.place_order("Laptop", 2, Decimal(2000))
