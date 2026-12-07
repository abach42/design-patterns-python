from .state import InvalidTransitionError, State


class ArchiveState(State):
    def publish(self) -> State:
        raise InvalidTransitionError("An archived document cannot be published again")

    def archive(self) -> State:
        raise InvalidTransitionError("The document is already archived")

    @property
    def name(self) -> str:
        return "Archived"
