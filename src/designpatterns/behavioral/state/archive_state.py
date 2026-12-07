from __future__ import annotations

from typing import TYPE_CHECKING

from .state import InvalidTransitionError, State

if TYPE_CHECKING:
    from .document import Document


class ArchiveState(State):
    def publish(self, context: Document) -> None:
        raise InvalidTransitionError("An archived document cannot be published again")

    def archive(self, context: Document) -> None:
        raise InvalidTransitionError("The document is already archived")

    @property
    def name(self) -> str:
        return "Archived"
