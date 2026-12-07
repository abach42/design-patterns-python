from .archive_state import ArchiveState
from .state import InvalidTransitionError, State


class PublishedState(State):
    def publish(self) -> State:
        raise InvalidTransitionError("The document is already published")

    def archive(self) -> State:
        return ArchiveState()

    @property
    def name(self) -> str:
        return "Published"
