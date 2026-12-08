from dataclasses import dataclass

from .colored_shape import ColoredShape


@dataclass(kw_only=True)
class SquarePrototype(ColoredShape):
    side: float
