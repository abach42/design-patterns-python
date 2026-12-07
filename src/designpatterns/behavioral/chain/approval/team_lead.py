from decimal import Decimal

from .approver import Approver
from .purchase import Purchase


class TeamLead(Approver):
    LIMIT = Decimal(1_000)

    @property
    def title(self) -> str:
        return "Team lead"

    def can_approve(self, purchase: Purchase) -> bool:
        return purchase.amount <= self.LIMIT
