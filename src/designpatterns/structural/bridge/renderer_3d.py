from designpatterns.geometry import Circle3D, Point, Point3D, Rectangle3D, Shape3D

from .renderer import Renderer


class Renderer3D(Renderer[Shape3D]):
    """Concrete Implementor: renders 3D shapes."""

    def render_circle(self, radius: float, center: Point) -> Circle3D:
        # assume z = 0 for simplicity
        return Circle3D(Point3D(center.x, center.y, 0), radius)

    def render_rectangle(self, width: float, height: float, top_left: Point) -> Rectangle3D:
        # assume z = 0 for simplicity
        return Rectangle3D(Point3D(top_left.x, top_left.y, 0), width, height)
