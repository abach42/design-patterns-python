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


Shape = Ellipse | Rectangle
