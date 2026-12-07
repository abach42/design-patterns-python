from designpatterns.behavioral.memento.caretaker import Caretaker
from designpatterns.behavioral.memento.originator import Originator


def test_restore_returns_to_the_saved_state() -> None:
    originator = Originator("foo")
    caretaker = Caretaker()

    originator.append_state("bar")
    caretaker.add_memento(originator.create_snapshot())
    originator.append_state("baz")
    assert originator.state == "foo, bar, baz"

    originator.restore_snapshot(caretaker.get_memento(0))

    assert originator.state == "foo, bar"


def test_caretaker_keeps_a_history() -> None:
    originator = Originator("foo")
    caretaker = Caretaker()

    caretaker.add_memento(originator.create_snapshot())
    originator.append_state("bar")
    caretaker.add_memento(originator.create_snapshot())

    originator.restore_snapshot(caretaker.get_memento(0))
    assert originator.state == "foo"

    originator.restore_snapshot(caretaker.get_memento(1))
    assert originator.state == "foo, bar"
