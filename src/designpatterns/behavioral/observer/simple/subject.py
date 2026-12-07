from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from ..route_entity import RouteEntity
    from .observer import Observer


class Subject(Protocol):
    def attach_observer(self, observer: Observer) -> None: ...

    def detach_observer(self, observer: Observer) -> None: ...

    def set_state_entity(self, entity: RouteEntity) -> None: ...

    def get_state_entity(self) -> RouteEntity | None: ...
