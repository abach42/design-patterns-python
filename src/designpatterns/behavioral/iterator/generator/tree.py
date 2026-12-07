from __future__ import annotations

from collections.abc import Iterator


class Tree[T]:
    """An aggregate whose structure a client does not need to know to traverse it."""

    def __init__(self, value: T, *children: Tree[T]) -> None:
        self._value = value
        self._children = children

    # a generator is the most Pythonic custom iterator: Python keeps the traversal state
    def __iter__(self) -> Iterator[T]:
        yield self._value
        for child in self._children:
            yield from child
