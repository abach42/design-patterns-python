from ..route_entity import RouteEntity
from .observer import Observer


class CalculateDurationObserver(Observer):
    """Reacts outside the subject: it keeps the travel time of the latest route."""

    SPEED_KMH = 5.0

    def __init__(self) -> None:
        self._duration_h: float | None = None

    @property
    def duration_h(self) -> float | None:
        return self._duration_h

    def update(self, entity: RouteEntity) -> None:
        self._duration_h = entity.distance / self.SPEED_KMH
