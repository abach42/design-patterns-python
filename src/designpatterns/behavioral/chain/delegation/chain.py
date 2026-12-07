from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .handler import Handler


@dataclass(frozen=True)
class Member:
    name: str
    age: int


class Chain:
    """Owns the order of the handlers; the handlers know nothing about each other."""

    def __init__(self) -> None:
        self._handlers: list[Handler] = []

    def add(self, handler: Handler) -> Chain:
        self._handlers.append(handler)
        return self

    def process(self, members: list[Member]) -> list[Member]:
        for handler in self._handlers:
            members = handler.handle(members)

        return members
