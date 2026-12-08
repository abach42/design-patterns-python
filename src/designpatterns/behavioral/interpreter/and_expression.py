from dataclasses import dataclass

from .context import Context
from .expression import Expression


@dataclass(frozen=True)
class AndExpression(Expression):
    """NonTerminalExpression: true if both sub-expressions are true."""

    first: Expression
    second: Expression

    def interpret(self, context: Context) -> bool:
        return self.first.interpret(context) and self.second.interpret(context)
