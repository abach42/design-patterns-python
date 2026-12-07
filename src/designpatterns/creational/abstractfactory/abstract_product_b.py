class AbstractProductB:
    """Base class with shared behavior; each family provides its own subclass."""

    def __init__(self, product_id: str) -> None:
        self.id = product_id

    def __str__(self) -> str:
        return f"Id:{self.id}"
