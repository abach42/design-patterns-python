import pytest

from designpatterns.behavioral.visitor.elephant_element import ElephantElement
from designpatterns.behavioral.visitor.feeding_visitor import FeedingVisitor
from designpatterns.behavioral.visitor.lion_element import LionElement
from designpatterns.behavioral.visitor.object_structure import ObjectStructure
from designpatterns.behavioral.visitor.veterinarian_visitor import VeterinarianVisitor


@pytest.fixture
def lion() -> LionElement:
    return LionElement()


@pytest.fixture
def elephant() -> ElephantElement:
    return ElephantElement()


@pytest.fixture
def zoo(lion: LionElement, elephant: ElephantElement) -> ObjectStructure:
    zoo = ObjectStructure()
    zoo.add_animal(lion)
    zoo.add_animal(elephant)
    return zoo


def test_feeding_visitor_feeds_each_animal_its_own_food(
    zoo: ObjectStructure, lion: LionElement, elephant: ElephantElement
) -> None:
    zoo.visit_animals(FeedingVisitor())

    assert lion.meat_eaten_kg == FeedingVisitor.MEAT_PER_LION_KG
    assert elephant.hay_eaten_kg == FeedingVisitor.HAY_PER_ELEPHANT_KG


def test_veterinarian_visitor_checks_each_animal_its_own_way(
    zoo: ObjectStructure, lion: LionElement, elephant: ElephantElement
) -> None:
    zoo.visit_animals(VeterinarianVisitor())

    assert lion.teeth_checked
    assert elephant.trunk_checked


def test_visitors_do_not_interfere(
    zoo: ObjectStructure, lion: LionElement, elephant: ElephantElement
) -> None:
    zoo.visit_animals(FeedingVisitor())

    assert not lion.teeth_checked
    assert not elephant.trunk_checked
