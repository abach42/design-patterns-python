from .abstract_observer import AbstractObserver
from .route_entity import RouteEntity


class CalculateDistanceObserver(AbstractObserver):
    def update(self, entity: RouteEntity) -> None:
        entity.distance = entity.calculate_distance()
