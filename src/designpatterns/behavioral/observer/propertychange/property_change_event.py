from dataclasses import dataclass
from typing import Protocol


# modelled after java.beans.PropertyChangeEvent / PropertyChangeListener
@dataclass(frozen=True)
class PropertyChangeEvent[T]:
    source: object
    property_name: str
    old_value: T | None
    new_value: T


class PropertyChangeListener[T](Protocol):
    def property_change(self, event: PropertyChangeEvent[T]) -> None: ...
