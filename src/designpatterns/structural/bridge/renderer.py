from typing import Protocol

from designpatterns.geometry import Point


# "Implementor": R is what this renderer produces, e.g. 2D or 3D shapes
class Renderer[R](Protocol):
    def render_circle(self, radius: float, center: Point) -> R: ...

    def render_rectangle(self, width: float, height: float, top_left: Point) -> R: ...
