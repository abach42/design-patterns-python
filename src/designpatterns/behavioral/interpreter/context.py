from collections.abc import Mapping
from dataclasses import dataclass


class UndefinedVariableError(LookupError):
    """Raised for a variable the context does not define, e.g. a typo in the expression."""


@dataclass(frozen=True)
class Context:
    variables: Mapping[str, bool]

    def lookup(self, name: str) -> bool:
        # fail loudly: a silent default would turn a typo into a plausible, wrong result
        if name not in self.variables:
            raise UndefinedVariableError(f"Undefined variable {name!r}")
        return self.variables[name]
