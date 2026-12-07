from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Member:
    name: str
    age: int


class AbstractHandler(ABC):
    """Handler that works on a shared data context and passes control on."""

    def __init__(self, members: list[Member]) -> None:
        self._next: AbstractHandler | None = None
        self.members = members

    def set_next(self, next_handler: AbstractHandler) -> None:
        self._next = next_handler

    @abstractmethod
    def handle(self) -> None: ...

    def handle_next(self) -> None:
        if self._next is not None:
            self._next.handle()

    @staticmethod
    def initialize_chain(
        first_handler: AbstractHandler, *more_handlers: AbstractHandler
    ) -> AbstractHandler:
        handler = first_handler
        for next_handler in more_handlers:
            handler.set_next(next_handler)
            handler = next_handler

        return first_handler
