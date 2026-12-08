from ..route_entity import RouteEntity
from .observer import Observer
from .subject import Subject


class ConcreteRoutingSubject(Subject):
    def __init__(self) -> None:
        self._observers: list[Observer] = []
        self._entity: RouteEntity | None = None

    def attach_observer(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach_observer(self, observer: Observer) -> None:
        self._observers.remove(observer)

    @property
    def state_entity(self) -> RouteEntity | None:
        return self._entity

    @state_entity.setter
    def state_entity(self, entity: RouteEntity) -> None:
        self._entity = entity
        self._notify_observers(entity)

    def _notify_observers(self, entity: RouteEntity) -> None:
        for observer in self._observers:
            observer.update(entity)
