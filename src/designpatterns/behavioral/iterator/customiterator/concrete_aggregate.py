from collections.abc import Iterable

from .concrete_iterator import ConcreteIterator


# Python's name for "create_iterator" is __iter__: it makes the aggregate work in a for loop
class ConcreteAggregate[T](Iterable[T]):
    def __init__(self, items: Iterable[T]) -> None:
        # a copy: changes to the caller's list do not affect a running traversal
        self._items = tuple(items)

    def __iter__(self) -> ConcreteIterator[T]:
        return ConcreteIterator(self._items)
