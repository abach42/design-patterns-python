from .strategy import Strategy


class CalculatorContext:
    def __init__(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def calculate(self, first_operand: int, second_operand: int) -> int:
        return self._strategy.perform_operation(first_operand, second_operand)
