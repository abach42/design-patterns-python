from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .route_entity import RouteEntity
    from .subject import Subject


class AbstractObserver(ABC):
    """Registers itself with the subject on creation."""

    def __init__(self, subject: Subject) -> None:
        subject.attach_observer(self)

    @abstractmethod
    def update(self, entity: RouteEntity) -> None: ...
