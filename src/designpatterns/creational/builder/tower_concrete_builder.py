from typing import Self

from .builder import Builder, CoolerType
from .tower_product import TowerProduct


class TowerConcreteBuilder(Builder):
    def add_cooler(self) -> Self:
        self._cooler = CoolerType.LARGE
        return self

    def build(self) -> TowerProduct:
        return TowerProduct(self._cpu, self._ram_size, self._hard_disk_size, self._cooler)
