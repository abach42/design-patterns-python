import pytest

from designpatterns.behavioral.state.document import Document
from designpatterns.behavioral.state.state import InvalidTransitionError


def test_valid_transitions() -> None:
    document = Document()
    assert document.state_name == "Draft"

    document.publish()
    assert document.state_name == "Published"

    document.archive()
    assert document.state_name == "Archived"


def test_invalid_transitions() -> None:
    document = Document()

    with pytest.raises(InvalidTransitionError):
        document.archive()
    document.publish()

    with pytest.raises(InvalidTransitionError):
        document.publish()
    document.archive()

    with pytest.raises(InvalidTransitionError):
        document.publish()
    with pytest.raises(InvalidTransitionError):
        document.archive()
