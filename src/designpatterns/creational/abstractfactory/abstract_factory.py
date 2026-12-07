from typing import Protocol

from .abstract_product_a import AbstractProductA
from .abstract_product_b import AbstractProductB


class AbstractFactory(Protocol):
    def create_product_a(self) -> AbstractProductA: ...

    def create_product_b(self) -> AbstractProductB: ...
