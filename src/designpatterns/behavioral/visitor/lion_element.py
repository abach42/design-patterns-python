from .element import Element
from .visitor import Visitor


class LionElement(Element):
    """Its interface differs from the elephant's: that is why the visitor needs double dispatch."""

    def __init__(self) -> None:
        self._meat_eaten_kg = 0.0
        self._teeth_checked = False

    def accept(self, visitor: Visitor) -> None:
        visitor.visit_lion(self)

    def eat_meat(self, kg: float) -> None:
        self._meat_eaten_kg += kg

    @property
    def meat_eaten_kg(self) -> float:
        return self._meat_eaten_kg

    def check_teeth(self) -> None:
        self._teeth_checked = True

    @property
    def teeth_checked(self) -> bool:
        return self._teeth_checked
