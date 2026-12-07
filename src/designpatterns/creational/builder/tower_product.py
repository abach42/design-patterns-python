from dataclasses import dataclass

from .builder import CoolerType


@dataclass(frozen=True)
class TowerProduct:
    cpu: str
    ram_size: int
    hard_disk_size: int
    cooler: CoolerType | None
