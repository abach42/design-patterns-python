from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from .property_change_event import PropertyChangeEvent, PropertyChangeListener
from .subject import STATE_ENTITY

if TYPE_CHECKING:
    from .route_entity import RouteEntity
    from .subject import Subject


class AbstractObserver(PropertyChangeListener["RouteEntity"], ABC):
    """Registers itself with the subject and reacts only to changes of the route entity."""

    def __init__(self, subject: Subject) -> None:
        subject.attach_observer(self)

    def property_change(self, event: PropertyChangeEvent[RouteEntity]) -> None:
        if event.property_name == STATE_ENTITY:
            self.on_entity_change(event.new_value)

    @abstractmethod
    def on_entity_change(self, entity: RouteEntity) -> None: ...
