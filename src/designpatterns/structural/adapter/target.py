from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Record:
    id: int
    name: str


class Target[T](Protocol):
    def fetch_data(self) -> T: ...
