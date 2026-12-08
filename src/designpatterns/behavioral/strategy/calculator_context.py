from .strategy import Strategy


class CalculatorContext:
    def __init__(self, strategy: Strategy) -> None:
        # public: the client may exchange the strategy at runtime
        self.strategy = strategy

    def calculate(self, first_operand: int, second_operand: int) -> int:
        return self.strategy.perform_operation(first_operand, second_operand)
