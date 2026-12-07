from .observer import Observer
from .route_entity import RouteEntity


class CalculateDurationObserver(Observer):
    """Reacts outside the subject: it keeps the travel time of the latest route."""

    SPEED_KMH = 5.0

    def __init__(self) -> None:
        self.duration_h: float | None = None

    def update(self, entity: RouteEntity) -> None:
        self.duration_h = entity.distance / self.SPEED_KMH
