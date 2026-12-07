from decimal import Decimal

import pytest

from designpatterns.structural.decorator.chocolate_decorator import ChocolateDecorator
from designpatterns.structural.decorator.component import Component
from designpatterns.structural.decorator.dark_roast_component import DarkRoastComponent
from designpatterns.structural.decorator.espresso_component import EspressoComponent
from designpatterns.structural.decorator.foam_milk_decorator import FoamMilkDecorator
from designpatterns.structural.decorator.house_blend_component import HouseBlendComponent
from designpatterns.structural.decorator.soy_decorator import SoyDecorator


@pytest.mark.parametrize(
    ("component", "expected_price"),
    [
        pytest.param(
            FoamMilkDecorator(ChocolateDecorator(EspressoComponent())),
            Decimal("7.87"),
            id="Espresso+Chocolate+FoamMilk",
        ),
        pytest.param(SoyDecorator(DarkRoastComponent()), Decimal("7.78"), id="Soy+DarkRoast"),
        pytest.param(
            FoamMilkDecorator(HouseBlendComponent()), Decimal("5.38"), id="FoamMilk+HouseBlend"
        ),
    ],
)
def test_decorator_calculates(component: Component, expected_price: Decimal) -> None:
    assert component.calculate_price() == expected_price
