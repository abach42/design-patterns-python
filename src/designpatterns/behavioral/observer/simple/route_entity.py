import math
from dataclasses import dataclass

from designpatterns.geometry import Point


@dataclass
class RouteEntity:
    name: str
    location: Point
    destination: Point
    distance: float = 0.0
    duration: float = 0.0

    # derived from location and destination only, so observers do not depend on each other
    def calculate_distance(self) -> float:
        return math.dist(
            (self.location.x, self.location.y),
            (self.destination.x, self.destination.y),
        )
