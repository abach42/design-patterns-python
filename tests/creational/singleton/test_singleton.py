from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor

import pytest

from designpatterns.creational.singleton.singleton import Singleton


@pytest.fixture(autouse=True)
def fresh_singleton() -> Iterator[None]:
    # global state leaks between tests: this reset is the testing cost of a singleton
    Singleton._instance = None
    yield
    Singleton._instance = None


def test_every_call_returns_the_same_instance() -> None:
    assert Singleton() is Singleton()


def test_state_survives_further_calls() -> None:
    Singleton().set("language", "de")

    assert Singleton().get("language") == "de"


def test_threads_share_one_instance() -> None:
    with ThreadPoolExecutor(max_workers=8) as executor:
        instances = list(executor.map(lambda _: Singleton(), range(100)))

    assert len({id(instance) for instance in instances}) == 1
