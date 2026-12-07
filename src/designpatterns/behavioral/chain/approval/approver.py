from __future__ import annotations

from abc import ABC, abstractmethod

from .purchase import Purchase


class NotApprovedError(Exception):
    """Raised when the request reaches the end of the chain and nobody handled it."""


class Approver(ABC):
    """Handler: either handles the request itself or passes it to its successor."""

    def __init__(self) -> None:
        self._next: Approver | None = None

    def set_next(self, next_approver: Approver) -> Approver:
        self._next = next_approver
        return next_approver

    def approve(self, purchase: Purchase) -> str:
        if self.can_approve(purchase):
            return self.title
        if self._next is None:
            raise NotApprovedError(f"Nobody may approve {purchase.amount} for {purchase.purpose}")
        return self._next.approve(purchase)

    @property
    @abstractmethod
    def title(self) -> str: ...

    @abstractmethod
    def can_approve(self, purchase: Purchase) -> bool: ...
