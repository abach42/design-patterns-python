from .element import Element
from .visitor import Visitor


class LionElement(Element):
    def __init__(self) -> None:
        self._fed = False
        self._health_checked = False

    def accept(self, visitor: Visitor) -> None:
        visitor.visit_lion(self)

    @property
    def is_fed(self) -> bool:
        return self._fed

    def feed_lion(self) -> None:
        self._fed = True

    @property
    def is_health_checked(self) -> bool:
        return self._health_checked

    def care_lion(self) -> None:
        self._health_checked = True
