from __future__ import annotations

from typing import TYPE_CHECKING

from .published_state import PublishedState
from .state import InvalidTransitionError, State

if TYPE_CHECKING:
    from .document import Document


class DraftState(State):
    def publish(self, context: Document) -> None:
        context.state = PublishedState()

    def archive(self, context: Document) -> None:
        raise InvalidTransitionError("A draft cannot be archived directly")

    @property
    def name(self) -> str:
        return "Draft"
