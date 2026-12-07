from abc import ABC, abstractmethod
from enum import StrEnum
from typing import Self


class CoolerType(StrEnum):
    SMALL = "SMALL"
    LARGE = "LARGE"


class Builder(ABC):
    """Collects the parts step by step; each concrete builder decides how to assemble them."""

    def __init__(self) -> None:
        self._cpu = ""
        self._ram_size = 0
        self._hard_disk_size = 0
        self._cooler: CoolerType | None = None

    def set_cpu(self, cpu: str) -> Self:
        self._cpu = cpu
        return self

    def set_ram_size(self, ram_size: int) -> Self:
        self._ram_size = ram_size
        return self

    def set_hard_disk_size(self, hard_disk_size: int) -> Self:
        self._hard_disk_size = hard_disk_size
        return self

    @abstractmethod
    def add_cooler(self) -> Self: ...
