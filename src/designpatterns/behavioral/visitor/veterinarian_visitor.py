from .elephant_element import ElephantElement
from .lion_element import LionElement
from .visitor import Visitor


class VeterinarianVisitor(Visitor):
    def visit_lion(self, lion: LionElement) -> None:
        lion.check_teeth()

    def visit_elephant(self, elephant: ElephantElement) -> None:
        elephant.check_trunk()
