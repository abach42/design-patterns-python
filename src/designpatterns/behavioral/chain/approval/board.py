from .approver import Approver
from .purchase import Purchase


class Board(Approver):
    @property
    def title(self) -> str:
        return "Board"

    def can_approve(self, purchase: Purchase) -> bool:
        # the last handler of the chain: it has no limit
        return purchase.amount > 0
