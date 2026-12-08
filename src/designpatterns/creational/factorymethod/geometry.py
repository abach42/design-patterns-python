"""Small immutable geometry value objects used by this pattern."""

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
