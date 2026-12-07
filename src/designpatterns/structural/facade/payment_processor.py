from decimal import Decimal


class PaymentProcessor:
    def process_payment(self, amount: Decimal) -> bool:
        # simulates a payment provider
        return amount > 0
