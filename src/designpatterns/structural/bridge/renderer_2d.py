from designpatterns.geometry import Ellipse, Point, Rectangle, Shape2D

from .renderer import Renderer


class Renderer2D(Renderer[Shape2D]):
    """Concrete Implementor: renders flat 2D shapes."""

    def render_circle(self, radius: float, center: Point) -> Ellipse:
        return Ellipse(
            center.x - radius,  # x-coordinate of the top-left corner
            center.y - radius,  # y-coordinate of the top-left corner
            2 * radius,  # width
            2 * radius,  # height
        )

    def render_rectangle(self, width: float, height: float, top_left: Point) -> Rectangle:
        return Rectangle(top_left.x, top_left.y, width, height)
