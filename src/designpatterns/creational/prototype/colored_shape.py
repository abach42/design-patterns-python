from dataclasses import dataclass

from .prototype import Prototype


# kw_only: subclasses may add fields without defaults after these ones
@dataclass(kw_only=True)
class ColoredShape(Prototype):
    x: float
    y: float
    color: str
