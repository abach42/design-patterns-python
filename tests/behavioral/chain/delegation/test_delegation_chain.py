from designpatterns.behavioral.chain.delegation.chain import Chain
from designpatterns.behavioral.chain.delegation.filter_handler import FilterHandler
from designpatterns.behavioral.chain.delegation.member import Member
from designpatterns.behavioral.chain.delegation.sort_by_age_handler import SortByAgeHandler


def test_chain_filters_and_sorts_data() -> None:
    members = [Member("John", 50), Member("Doe", 62), Member("Marilyn", 32)]

    result = Chain().add(FilterHandler(40)).add(SortByAgeHandler()).process(members)

    assert result == [Member("John", 50), Member("Doe", 62)]


def test_chain_sorts_data() -> None:
    members = [Member("John", 50), Member("Doe", 62), Member("Marilyn", 32)]

    result = Chain().add(SortByAgeHandler()).process(members)

    assert result[0] == Member("Marilyn", 32)


def test_chain_filters_data() -> None:
    members = [Member("John", 50), Member("Doe", 62), Member("Marilyn", 32)]

    result = Chain().add(FilterHandler(40)).process(members)

    assert Member("Marilyn", 32) not in result


def test_chain_does_not_change_its_input() -> None:
    members = [Member("John", 50), Member("Marilyn", 32)]

    Chain().add(FilterHandler(40)).add(SortByAgeHandler()).process(members)

    assert members == [Member("John", 50), Member("Marilyn", 32)]


def test_chain_keeps_empty_data_empty() -> None:
    assert Chain().add(FilterHandler()).add(SortByAgeHandler()).process([]) == []
