from .published_state import PublishedState
from .state import InvalidTransitionError, State


class DraftState(State):
    def publish(self) -> State:
        return PublishedState()

    def archive(self) -> State:
        raise InvalidTransitionError("A draft cannot be archived directly")

    @property
    def name(self) -> str:
        return "Draft"
