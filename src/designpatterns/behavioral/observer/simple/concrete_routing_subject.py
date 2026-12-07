from .abstract_observer import AbstractObserver
from .route_entity import RouteEntity
from .subject import Subject


class ConcreteRoutingSubject(Subject):
    def __init__(self) -> None:
        self._observers: list[AbstractObserver] = []
        self._entity: RouteEntity | None = None

    def attach_observer(self, observer: AbstractObserver) -> None:
        self._observers.append(observer)

    def detach_observer(self, observer: AbstractObserver) -> None:
        self._observers.remove(observer)

    def notify_observers(self, entity: RouteEntity) -> None:
        for observer in self._observers:
            observer.update(entity)

    def set_state_entity(self, entity: RouteEntity) -> None:
        self._entity = entity
        self.notify_observers(entity)

    def get_state_entity(self) -> RouteEntity | None:
        return self._entity
