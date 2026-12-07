from abc import ABC, abstractmethod

from designpatterns.geometry import Point, Shape2D

from .product import Product


class Creator(ABC):
    """Has its own logic and leaves only the choice of the product to its subclasses."""

    # the factory method
    @abstractmethod
    def create_product(self, position: Point) -> Product: ...

    # works with every product a subclass creates, without knowing its concrete type
    def draw_row(self, start: Point, count: int, spacing: float) -> list[Shape2D]:
        return [
            self.create_product(Point(start.x + index * spacing, start.y)).get_shape()
            for index in range(count)
        ]
