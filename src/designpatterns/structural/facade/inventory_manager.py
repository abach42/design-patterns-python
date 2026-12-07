class InventoryManager:
    def check_stock(self, product: str, quantity: int) -> bool:
        # simulates a stock lookup
        return bool(product) and quantity > 0
