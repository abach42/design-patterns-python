import pytest

from designpatterns.behavioral.strategy.addition_strategy import AdditionStrategy
from designpatterns.behavioral.strategy.calculator_context import CalculatorContext
from designpatterns.behavioral.strategy.division_strategy import DivisionStrategy
from designpatterns.behavioral.strategy.multiplication_strategy import MultiplicationStrategy
from designpatterns.behavioral.strategy.strategy import Strategy
from designpatterns.behavioral.strategy.subtraction_strategy import SubtractionStrategy


@pytest.mark.parametrize(
    ("strategy", "operands", "expected_result"),
    [
        pytest.param(AdditionStrategy(), (1, 1), 2, id="1+1"),
        pytest.param(SubtractionStrategy(), (1, 1), 0, id="1-1"),
        pytest.param(MultiplicationStrategy(), (2, 3), 6, id="2*3"),
        pytest.param(DivisionStrategy(), (4, 2), 2, id="4/2"),
    ],
)
def test_strategy_calculates(
    strategy: Strategy, operands: tuple[int, int], expected_result: int
) -> None:
    calculator = CalculatorContext(strategy)

    assert calculator.calculate(*operands) == expected_result


def test_strategy_can_be_exchanged_at_runtime() -> None:
    calculator = CalculatorContext(AdditionStrategy())
    assert calculator.calculate(2, 6) == 8

    calculator.set_strategy(MultiplicationStrategy())
    assert calculator.calculate(2, 6) == 12


def test_division_by_zero_raises() -> None:
    calculator = CalculatorContext(DivisionStrategy())

    with pytest.raises(ZeroDivisionError):
        calculator.calculate(1, 0)
