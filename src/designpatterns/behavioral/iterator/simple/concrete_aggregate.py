from collections.abc import Iterable, Iterator


class ConcreteAggregate[T](Iterable[T]):
    def __init__(self, items: Iterable[T]) -> None:
        self._items = tuple(items)

    def __iter__(self) -> Iterator[T]:
        # delegate to the built-in iterator of the tuple
        return iter(self._items)
