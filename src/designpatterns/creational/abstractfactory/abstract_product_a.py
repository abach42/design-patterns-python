class AbstractProductA:
    """Base class with shared behavior; each family provides its own subclass."""

    def __init__(self, name: str) -> None:
        self.name = name

    def __str__(self) -> str:
        return f"Name:{self.name}"
