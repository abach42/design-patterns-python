from typing import Protocol

from designpatterns.geometry import Shape2D


class Product(Protocol):
    def get_shape(self) -> Shape2D: ...
