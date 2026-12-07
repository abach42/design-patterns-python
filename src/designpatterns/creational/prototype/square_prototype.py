from dataclasses import dataclass

from .prototype import Prototype


@dataclass
class SquarePrototype(Prototype):
    side: int = 0
