from dataclasses import dataclass

from .point_3d import Point3D


# value object only; not part of the pattern
@dataclass(frozen=True)
class Circle3D:
    center: Point3D
    radius: float
