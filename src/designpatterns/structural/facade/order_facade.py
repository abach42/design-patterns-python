from decimal import Decimal

from .inventory_manager import InventoryManager
from .payment_processor import PaymentProcessor
from .shipping_service import ShippingService


class OrderFailedError(Exception):
    """Raised when a subsystem refuses the order."""


class OrderFacade:
    """One simple entry point to three subsystems.

    The subsystems can be injected (e.g. in tests); without arguments the facade
    builds the default ones, so a client still only needs OrderFacade().
    """

    def __init__(
        self,
        payment_processor: PaymentProcessor | None = None,
        inventory_manager: InventoryManager | None = None,
        shipping_service: ShippingService | None = None,
    ) -> None:
        self._payment_processor = payment_processor or PaymentProcessor()
        self._inventory_manager = inventory_manager or InventoryManager()
        self._shipping_service = shipping_service or ShippingService()

    def place_order(self, product: str, quantity: int, amount: Decimal) -> str:
        if not self._inventory_manager.check_stock(product, quantity):
            raise OrderFailedError("Not enough stock")
        if not self._payment_processor.process_payment(amount):
            raise OrderFailedError("Payment declined")
        return self._shipping_service.ship_product(product, quantity)
