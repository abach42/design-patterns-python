from collections.abc import Callable

import pytest

from designpatterns.creational.builder.barebone_concrete_builder import BareboneConcreteBuilder
from designpatterns.creational.builder.barebone_product import BareboneProduct
from designpatterns.creational.builder.builder import Builder, CoolerType
from designpatterns.creational.builder.director import Director
from designpatterns.creational.builder.tower_concrete_builder import TowerConcreteBuilder
from designpatterns.creational.builder.tower_product import TowerProduct

type Recipe = Callable[[Director, Builder], None]


@pytest.mark.parametrize(
    ("recipe", "expected_product"),
    [
        pytest.param(
            Director.construct_basic_computer,
            BareboneProduct("Intel Core i3", 16, 500, CoolerType.SMALL),
            id="basic",
        ),
        pytest.param(
            Director.construct_gaming_computer,
            BareboneProduct("Intel Core i9", 64, 2000, CoolerType.SMALL),
            id="gaming",
        ),
    ],
)
def test_barebone_builder(recipe: Recipe, expected_product: BareboneProduct) -> None:
    builder = BareboneConcreteBuilder()
    recipe(Director(), builder)

    assert builder.build() == expected_product


@pytest.mark.parametrize(
    ("recipe", "expected_product"),
    [
        pytest.param(
            Director.construct_basic_computer,
            TowerProduct("Intel Core i3", 16, 500, CoolerType.LARGE),
            id="basic",
        ),
        pytest.param(
            Director.construct_gaming_computer,
            TowerProduct("Intel Core i9", 64, 2000, CoolerType.LARGE),
            id="gaming",
        ),
    ],
)
def test_tower_builder(recipe: Recipe, expected_product: TowerProduct) -> None:
    builder = TowerConcreteBuilder()
    recipe(Director(), builder)

    assert builder.build() == expected_product
