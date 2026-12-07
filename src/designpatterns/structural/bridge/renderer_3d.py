from designpatterns.geometry import Point

from .geom.circle_3d import Circle3D
from .geom.point_3d import Point3D
from .geom.rectangle_3d import Rectangle3D
from .renderer import Renderer


# "Concrete Implementor"
class Renderer3D(Renderer):
    def render_circle(self, radius: float, center: Point) -> Circle3D:
        # assume z = 0 for simplicity
        return Circle3D(Point3D(center.x, center.y, 0), radius)

    def render_rectangle(self, width: float, height: float, top_left: Point) -> Rectangle3D:
        # assume z = 0 for simplicity
        return Rectangle3D(Point3D(top_left.x, top_left.y, 0), width, height)
