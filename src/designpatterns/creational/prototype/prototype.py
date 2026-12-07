import copy
from dataclasses import dataclass
from typing import Self


@dataclass
class Prototype:
    """A mutable point with a color; clone() creates an independent copy of it."""

    x: float = 0
    y: float = 0
    color: str = ""

    def clone(self) -> Self:
        # deepcopy also copies subclass fields and nested mutable objects
        return copy.deepcopy(self)
