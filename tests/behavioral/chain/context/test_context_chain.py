from designpatterns.behavioral.chain.context.abstract_handler import AbstractHandler
from designpatterns.behavioral.chain.context.filter_handler import FilterHandler
from designpatterns.behavioral.chain.context.member import Member
from designpatterns.behavioral.chain.context.sort_by_age_handler import SortByAgeHandler


def test_chain_filters_and_sorts_data() -> None:
    members = [Member("John", 50), Member("Doe", 62), Member("Marilyn", 32)]

    AbstractHandler.initialize_chain(
        FilterHandler(members, 40),
        SortByAgeHandler(members),
    ).handle()

    assert members == [Member("John", 50), Member("Doe", 62)]


def test_chain_sorts_data() -> None:
    members = [Member("Doe", 62), Member("Marilyn", 32), Member("John", 50)]

    AbstractHandler.initialize_chain(SortByAgeHandler(members)).handle()

    assert members[0] == Member("Marilyn", 32)


def test_chain_filters_data() -> None:
    members = [Member("Doe", 62), Member("John", 50), Member("Marilyn", 32)]

    AbstractHandler.initialize_chain(FilterHandler(members, 40)).handle()

    assert Member("Marilyn", 32) not in members


def test_chain_keeps_empty_data_empty() -> None:
    members: list[Member] = []

    AbstractHandler.initialize_chain(FilterHandler(members), SortByAgeHandler(members)).handle()

    assert members == []
