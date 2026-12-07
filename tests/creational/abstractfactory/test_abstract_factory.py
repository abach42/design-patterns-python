import pytest

from designpatterns.creational.abstractfactory.abstract_factory import AbstractFactory
from designpatterns.creational.abstractfactory.concrete_factory1 import ConcreteFactory1
from designpatterns.creational.abstractfactory.concrete_factory2 import ConcreteFactory2


@pytest.mark.parametrize(
    ("factory", "expected_product_a", "expected_product_b"),
    [
        pytest.param(ConcreteFactory1(), "Name:ProductA1", "Id:ProductB1", id="family 1"),
        pytest.param(ConcreteFactory2(), "Name:ProductA2", "Id:ProductB2", id="family 2"),
    ],
)
def test_factory_creates_a_consistent_product_family(
    factory: AbstractFactory, expected_product_a: str, expected_product_b: str
) -> None:
    assert str(factory.create_product_a()) == expected_product_a
    assert str(factory.create_product_b()) == expected_product_b
