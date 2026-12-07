from .element import Element
from .visitor import Visitor


class ElephantElement(Element):
    """Its interface differs from the lion's: that is why the visitor needs double dispatch."""

    def __init__(self) -> None:
        self._hay_eaten_kg = 0.0
        self._trunk_checked = False

    def accept(self, visitor: Visitor) -> None:
        visitor.visit_elephant(self)

    def eat_hay(self, kg: float) -> None:
        self._hay_eaten_kg += kg

    @property
    def hay_eaten_kg(self) -> float:
        return self._hay_eaten_kg

    def check_trunk(self) -> None:
        self._trunk_checked = True

    @property
    def trunk_checked(self) -> bool:
        return self._trunk_checked
