from dataclasses import dataclass


# the data that the pipeline variants process
@dataclass(frozen=True)
class Member:
    name: str
    age: int
