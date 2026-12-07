import copy
from typing import Self


class Prototype:
    """The role only: every subclass can clone itself, whatever fields it has."""

    def clone(self) -> Self:
        # deepcopy also copies subclass fields and nested mutable objects
        return copy.deepcopy(self)
