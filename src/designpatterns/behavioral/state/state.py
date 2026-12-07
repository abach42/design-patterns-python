from __future__ import annotations

from typing import Protocol


class InvalidTransitionError(RuntimeError):
    """Raised when the current state does not allow the requested transition."""


class State(Protocol):
    """Each transition returns the next state; the context only stores it."""

    def publish(self) -> State: ...

    def archive(self) -> State: ...

    @property
    def name(self) -> str: ...
