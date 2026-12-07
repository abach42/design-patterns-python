from dataclasses import dataclass

from .point_3d import Point3D


# value object only; not part of the pattern
@dataclass(frozen=True)
class Rectangle3D:
    top_left: Point3D
    width: float
    height: float
