from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from ..route_entity import RouteEntity
    from .observer import Observer


class Subject(Protocol):
    def attach_observer(self, observer: Observer) -> None: ...

    def detach_observer(self, observer: Observer) -> None: ...

    @property
    def state_entity(self) -> RouteEntity | None: ...

    # assigning a new entity notifies the attached observers
    @state_entity.setter
    def state_entity(self, entity: RouteEntity) -> None: ...
