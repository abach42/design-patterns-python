from abc import ABC, abstractmethod
from typing import final


class DataProcessor[T](ABC):
    """Abstract class: owns the template method and the invariant steps."""

    def __init__(self) -> None:
        self._saved_data: tuple[T, ...] = ()

    # template method; @final, so subclasses cannot change the order of the steps
    @final
    def process_data(self) -> None:
        data_list = self.fetch_data()
        processed = self.transform(data_list)
        self._save_data(processed)

    @property
    def saved_data(self) -> tuple[T, ...]:
        return self._saved_data

    # primitive operation: every subclass must provide it
    @abstractmethod
    def fetch_data(self) -> list[T]: ...

    # hook: default keeps the data unchanged, subclasses may override
    def transform(self, data_list: list[T]) -> list[T]:
        return data_list

    # invariant step: the same for every subclass
    def _save_data(self, data_list: list[T]) -> None:
        # simulates writing the data back to a database
        self._saved_data = tuple(data_list)
