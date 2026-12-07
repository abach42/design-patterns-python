from decimal import Decimal

from .approver import Approver
from .purchase import Purchase


class DepartmentHead(Approver):
    LIMIT = Decimal(10_000)

    @property
    def title(self) -> str:
        return "Department head"

    def can_approve(self, purchase: Purchase) -> bool:
        return purchase.amount <= self.LIMIT
