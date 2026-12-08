"""Small immutable geometry value objects used by this variant."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: float
    y: float
