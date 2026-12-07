from __future__ import annotations

from abc import ABC, abstractmethod


class AbstractHandler(ABC):
    def __init__(self) -> None:
        self._next: AbstractHandler | None = None

    def set_next(self, next_handler: AbstractHandler) -> None:
        self._next = next_handler

    @abstractmethod
    def handle(self) -> None: ...

    def handle_next(self) -> None:
        if self._next is not None:
            self._next.handle()
