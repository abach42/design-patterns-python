from __future__ import annotations

from typing import TYPE_CHECKING, Final, Protocol

if TYPE_CHECKING:
    from ..route_entity import RouteEntity
    from .property_change_event import PropertyChangeListener

STATE_ENTITY: Final = "state_entity"


class Subject(Protocol):
    def set_state_entity(self, entity: RouteEntity) -> None: ...

    def get_state_entity(self) -> RouteEntity | None: ...

    def attach_observer(self, listener: PropertyChangeListener[RouteEntity]) -> None: ...

    def detach_observer(self, listener: PropertyChangeListener[RouteEntity]) -> None: ...
