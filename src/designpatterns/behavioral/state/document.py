from .draft_state import DraftState
from .state import State


class Document:
    def __init__(self) -> None:
        # private: only the transitions of the current state may change it
        self._state: State = DraftState()

    def publish(self) -> None:
        self._state = self._state.publish()

    def archive(self) -> None:
        self._state = self._state.archive()

    @property
    def state_name(self) -> str:
        return self._state.name
