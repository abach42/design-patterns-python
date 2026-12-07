from ..route_entity import RouteEntity
from .abstract_observer import AbstractObserver


class RouteLogObserver(AbstractObserver):
    """Reacts outside the subject: it writes a log line for every new route."""

    def __init__(self) -> None:
        self._messages: list[str] = []

    def on_entity_change(self, entity: RouteEntity) -> None:
        self._messages.append(f"{entity.name}: {entity.distance:.2f} km")

    @property
    def messages(self) -> tuple[str, ...]:
        return tuple(self._messages)
