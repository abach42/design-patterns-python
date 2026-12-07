from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from ..route_entity import RouteEntity


class Observer(Protocol):
    def update(self, entity: RouteEntity) -> None: ...
