from designpatterns.behavioral.iterator.customiterator.concrete_aggregate import ConcreteAggregate


def test_aggregate_can_be_used_in_a_for_loop() -> None:
    aggregate = ConcreteAggregate([1, 2, 3])

    items = []
    for item in aggregate:
        items.append(item)

    assert items == [1, 2, 3]


def test_iterator_is_exhausted_after_the_last_item() -> None:
    iterator = iter(ConcreteAggregate([1]))

    assert next(iterator) == 1
    assert next(iterator, None) is None


def test_traversal_is_independent_of_later_changes_to_the_input() -> None:
    numbers = [1, 2]
    aggregate = ConcreteAggregate(numbers)

    numbers.append(3)

    assert list(aggregate) == [1, 2]
