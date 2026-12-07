from designpatterns.behavioral.iterator.simple.concrete_aggregate import ConcreteAggregate


def test_aggregate_delegates_to_the_built_in_iterator() -> None:
    aggregate = ConcreteAggregate([1, 2, 3, 4, 5])

    assert list(aggregate) == [1, 2, 3, 4, 5]
