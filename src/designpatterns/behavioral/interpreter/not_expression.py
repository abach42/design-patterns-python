from dataclasses import dataclass

from .context import Context
from .expression import Expression


@dataclass(frozen=True)
class NotExpression(Expression):
    """NonTerminalExpression: negates its sub-expression."""

    expression: Expression

    def interpret(self, context: Context) -> bool:
        return not self.expression.interpret(context)
