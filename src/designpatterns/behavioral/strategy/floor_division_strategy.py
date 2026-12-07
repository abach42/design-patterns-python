from .strategy import Strategy


class FloorDivisionStrategy(Strategy):
    def perform_operation(self, first_operand: int, second_operand: int) -> int:
        # rounds towards negative infinity (-7 // 2 == -4); raises ZeroDivisionError for 0
        return first_operand // second_operand
