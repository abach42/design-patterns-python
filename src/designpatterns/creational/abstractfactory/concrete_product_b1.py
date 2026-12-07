from .abstract_product_b import AbstractProductB


class ConcreteProductB1(AbstractProductB):
    def __init__(self) -> None:
        super().__init__("ProductB1")
