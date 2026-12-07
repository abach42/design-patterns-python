from .strategy import Strategy


class DivisionStrategy(Strategy):
    def perform_operation(self, first_operand: int, second_operand: int) -> int:
        # integer division; raises ZeroDivisionError for a zero divisor
        return first_operand // second_operand
