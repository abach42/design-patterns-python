from .elephant_element import ElephantElement
from .lion_element import LionElement
from .visitor import Visitor


class FeedingVisitor(Visitor):
    MEAT_PER_LION_KG = 7.0
    HAY_PER_ELEPHANT_KG = 150.0

    def visit_lion(self, lion: LionElement) -> None:
        lion.eat_meat(self.MEAT_PER_LION_KG)

    def visit_elephant(self, elephant: ElephantElement) -> None:
        elephant.eat_hay(self.HAY_PER_ELEPHANT_KG)
