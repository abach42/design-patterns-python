"""Small immutable geometry value objects shared by several examples."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: float
    y: float


@dataclass(frozen=True)
class Ellipse:
    x: float
    y: float
    width: float
    height: float


@dataclass(frozen=True)
class Rectangle:
    x: float
    y: float
    width: float
    height: float


Shape2D = Ellipse | Rectangle


@dataclass(frozen=True)
class Point3D:
    x: float
    y: float
    z: float


@dataclass(frozen=True)
class Circle3D:
    center: Point3D
    radius: float


@dataclass(frozen=True)
class Rectangle3D:
    top_left: Point3D
    width: float
    height: float


Shape3D = Circle3D | Rectangle3D
