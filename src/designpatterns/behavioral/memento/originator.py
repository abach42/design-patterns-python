class Memento:
    """Opaque snapshot: only the Originator reads it.

    Python cannot enforce this, so the Memento lives in the module of the Originator and
    keeps its state private: a leading underscore means "private to this module".
    The Caretaker can store and hand back a memento, but has no public way to look inside.
    """

    __slots__ = ("_state",)

    def __init__(self, state: str) -> None:
        self._state = state


class Originator:
    def __init__(self, state: str) -> None:
        self._state = state

    @property
    def state(self) -> str:
        return self._state

    def append_state(self, state: str) -> None:
        self._state += f", {state}"

    def create_snapshot(self) -> Memento:
        return Memento(self._state)

    def restore_snapshot(self, memento: Memento) -> None:
        self._state = memento._state
