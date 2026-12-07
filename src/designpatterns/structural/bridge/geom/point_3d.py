from dataclasses import dataclass


# value object only; not part of the pattern
@dataclass(frozen=True)
class Point3D:
    x: float
    y: float
    z: float
