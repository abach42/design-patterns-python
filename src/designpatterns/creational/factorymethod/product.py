from typing import Protocol

from designpatterns.geometry import Shape2D


class Product(Protocol):
    @property
    def shape(self) -> Shape2D: ...
