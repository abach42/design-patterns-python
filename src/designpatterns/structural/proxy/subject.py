from typing import Protocol


class Subject(Protocol):
    def fetch_data(self) -> str: ...
