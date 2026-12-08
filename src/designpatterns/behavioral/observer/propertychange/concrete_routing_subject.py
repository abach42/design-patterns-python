from ..route_entity import RouteEntity
from .property_change_event import PropertyChangeEvent, PropertyChangeListener
from .subject import STATE_ENTITY, Subject


class ConcreteRoutingSubject(Subject):
    def __init__(self) -> None:
        self._entity: RouteEntity | None = None
        self._listeners: list[PropertyChangeListener[RouteEntity]] = []

    @property
    def state_entity(self) -> RouteEntity | None:
        return self._entity

    @state_entity.setter
    def state_entity(self, entity: RouteEntity) -> None:
        old_value, self._entity = self._entity, entity

        event = PropertyChangeEvent(self, STATE_ENTITY, old_value, entity)
        for listener in self._listeners:
            listener.property_change(event)

    def attach_observer(self, listener: PropertyChangeListener[RouteEntity]) -> None:
        self._listeners.append(listener)

    def detach_observer(self, listener: PropertyChangeListener[RouteEntity]) -> None:
        # like java.beans.PropertyChangeSupport: detaching an unknown listener is a no-op
        if listener in self._listeners:
            self._listeners.remove(listener)
