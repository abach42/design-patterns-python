from .abstract_observer import AbstractObserver
from .route_entity import RouteEntity


class CalculateDurationObserver(AbstractObserver):
    """Reacts outside the subject: it keeps the travel time of the latest route."""

    SPEED_KMH = 5.0

    def __init__(self) -> None:
        self.duration_h: float | None = None

    def on_entity_change(self, entity: RouteEntity) -> None:
        self.duration_h = entity.distance / self.SPEED_KMH
