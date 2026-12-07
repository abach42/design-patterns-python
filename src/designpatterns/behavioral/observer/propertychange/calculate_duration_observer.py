from .abstract_observer import AbstractObserver
from .route_entity import RouteEntity


class CalculateDurationObserver(AbstractObserver):
    SPEED = 5

    def on_entity_change(self, entity: RouteEntity) -> None:
        # does not read the distance another observer wrote: the order of observers must not matter
        entity.duration = entity.calculate_distance() / self.SPEED
