from dataclasses import dataclass

from .colored_shape import ColoredShape


@dataclass(kw_only=True)
class CirclePrototype(ColoredShape):
    radius: float
