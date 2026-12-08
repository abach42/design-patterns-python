from dataclasses import dataclass


# the data that the handlers process
@dataclass(frozen=True)
class Member:
    name: str
    age: int
