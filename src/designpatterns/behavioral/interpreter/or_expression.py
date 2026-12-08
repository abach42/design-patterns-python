from dataclasses import dataclass

from .context import Context
from .expression import Expression


@dataclass(frozen=True)
class OrExpression(Expression):
    """NonTerminalExpression: true if at least one sub-expression is true."""

    first: Expression
    second: Expression

    def interpret(self, context: Context) -> bool:
        return self.first.interpret(context) or self.second.interpret(context)
