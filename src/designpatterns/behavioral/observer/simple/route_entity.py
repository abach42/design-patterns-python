import math
from dataclasses import dataclass

from designpatterns.geometry import Point


@dataclass(frozen=True)
class RouteEntity:
    name: str
    location: Point
    destination: Point

    # a derived value belongs to the entity; observers only read it
    @property
    def distance(self) -> float:
        return math.dist(
            (self.location.x, self.location.y),
            (self.destination.x, self.destination.y),
        )
