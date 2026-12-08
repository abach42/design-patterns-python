from designpatterns.geometry import Point

from .renderer import Renderer
from .shape import Shape


class CircleShape[R](Shape[R]):
    """Refined Abstraction: a circle, drawn by whatever renderer it gets."""

    def __init__(self, renderer: Renderer[R], radius: float, center: Point) -> None:
        super().__init__(renderer)
        self.radius = radius
        self.center = center

    def draw(self) -> R:
        return self._renderer.render_circle(self.radius, self.center)
