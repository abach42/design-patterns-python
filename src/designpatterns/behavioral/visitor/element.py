from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from .visitor import Visitor


class Element(Protocol):
    """Knows nothing about the operations: a new visitor never changes this interface."""

    def accept(self, visitor: Visitor) -> None: ...
