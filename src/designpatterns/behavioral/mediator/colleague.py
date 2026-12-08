from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .mediator import Mediator


class NotJoinedError(RuntimeError):
    """Raised when a colleague sends before it was added to a mediator."""


class Colleague(ABC):
    def __init__(self) -> None:
        self._mediator: Mediator | None = None
        self._last_received_message: str | None = None

    @property
    def last_received_message(self) -> str | None:
        return self._last_received_message

    # called by Mediator.add_colleague, so both sides are connected in one step
    def join(self, mediator: Mediator) -> None:
        self._mediator = mediator

    @abstractmethod
    def receive(self, message: str) -> None: ...

    def send(self, message: str) -> None:
        if self._mediator is None:
            raise NotJoinedError("Add the colleague to a mediator before sending")
        self._mediator.send_message(message, self)
