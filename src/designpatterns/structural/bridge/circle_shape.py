from designpatterns.geometry import Point

from .renderer import Renderer
from .shape import Shape


# "Refined Abstraction"
class CircleShape[R](Shape[R]):
    def __init__(self, renderer: Renderer[R], radius: float, center: Point) -> None:
        super().__init__(renderer)
        self.radius = radius
        self.center = center

    def draw(self) -> R:
        return self._renderer.render_circle(self.radius, self.center)
