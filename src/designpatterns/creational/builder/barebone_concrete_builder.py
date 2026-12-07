from typing import Self

from .barebone_product import BareboneProduct
from .builder import Builder, CoolerType


class BareboneConcreteBuilder(Builder):
    def add_cooler(self) -> Self:
        self._cooler = CoolerType.SMALL
        return self

    def build(self) -> BareboneProduct:
        return BareboneProduct(self._cpu, self._ram_size, self._hard_disk_size, self._cooler)
