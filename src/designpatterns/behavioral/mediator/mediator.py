from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .colleague import Colleague


class Mediator:
    def __init__(self) -> None:
        self._colleagues: list[Colleague] = []

    def add_colleague(self, colleague: Colleague) -> None:
        self._colleagues.append(colleague)

    def send_message(self, message: str, colleague: Colleague) -> None:
        for other in self._colleagues:
            if other is not colleague:
                other.receive(message)
