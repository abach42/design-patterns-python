from .element import Element
from .visitor import Visitor


class ElephantElement(Element):
    def __init__(self) -> None:
        self._fed = False
        self._health_checked = False

    def accept(self, visitor: Visitor) -> None:
        visitor.visit_elephant(self)

    @property
    def is_fed(self) -> bool:
        return self._fed

    def feed_elephant(self) -> None:
        self._fed = True

    @property
    def is_health_checked(self) -> bool:
        return self._health_checked

    def care_elephant(self) -> None:
        self._health_checked = True
