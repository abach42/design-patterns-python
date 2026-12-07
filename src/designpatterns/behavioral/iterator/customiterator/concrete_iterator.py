from collections.abc import Iterator, Sequence


class ConcreteIterator[T](Iterator[T]):
    """Keeps the traversal state; collections.abc.Iterator already provides __iter__."""

    def __init__(self, items: Sequence[T]) -> None:
        self._items = items
        self._position = 0

    def __next__(self) -> T:
        if self._position >= len(self._items):
            raise StopIteration
        item = self._items[self._position]
        self._position += 1
        return item
