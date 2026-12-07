from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from .visitor import Visitor


class Element(Protocol):
    def accept(self, visitor: Visitor) -> None: ...

    @property
    def is_fed(self) -> bool: ...

    @property
    def is_health_checked(self) -> bool: ...
