from designpatterns.geometry import Point

from .renderer import Renderer
from .shape import Shape


class RectangleShape[R](Shape[R]):
    """Refined Abstraction: a rectangle, drawn by whatever renderer it gets."""

    def __init__(self, renderer: Renderer[R], width: float, height: float, top_left: Point) -> None:
        super().__init__(renderer)
        self.width = width
        self.height = height
        self.top_left = top_left

    def draw(self) -> R:
        return self._renderer.render_rectangle(self.width, self.height, self.top_left)
