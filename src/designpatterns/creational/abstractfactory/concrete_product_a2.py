from .abstract_product_a import AbstractProductA


class ConcreteProductA2(AbstractProductA):
    def __init__(self) -> None:
        super().__init__("ProductA2")
