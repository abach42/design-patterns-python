from typing import Protocol

from ..member import Member


class Handler(Protocol):
    def handle(self, members: list[Member]) -> list[Member]: ...
