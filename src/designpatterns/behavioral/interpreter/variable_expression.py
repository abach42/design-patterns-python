from dataclasses import dataclass

from .context import Context
from .expression import Expression


@dataclass(frozen=True)
class VariableExpression(Expression):
    """TerminalExpression: looks up its value in the context."""

    name: str

    def interpret(self, context: Context) -> bool:
        return context.lookup(self.name)
