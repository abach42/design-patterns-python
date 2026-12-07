from dataclasses import dataclass

from .prototype import Prototype


@dataclass
class CirclePrototype(Prototype):
    radius: int = 0
