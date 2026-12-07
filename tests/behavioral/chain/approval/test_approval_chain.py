from decimal import Decimal

import pytest

from designpatterns.behavioral.chain.approval.approver import Approver, NotApprovedError
from designpatterns.behavioral.chain.approval.board import Board
from designpatterns.behavioral.chain.approval.department_head import DepartmentHead
from designpatterns.behavioral.chain.approval.purchase import Purchase
from designpatterns.behavioral.chain.approval.team_lead import TeamLead


@pytest.fixture
def chain() -> Approver:
    team_lead = TeamLead()
    team_lead.set_next(DepartmentHead()).set_next(Board())
    return team_lead


@pytest.mark.parametrize(
    ("amount", "expected_approver"),
    [
        pytest.param(Decimal(800), "Team lead", id="handled by the first handler"),
        pytest.param(Decimal(1_000), "Team lead", id="limit of the first handler"),
        pytest.param(Decimal(5_000), "Department head", id="passed on once"),
        pytest.param(Decimal(50_000), "Board", id="passed to the end of the chain"),
    ],
)
def test_the_first_handler_that_can_approve_handles_the_request(
    chain: Approver, amount: Decimal, expected_approver: str
) -> None:
    assert chain.approve(Purchase("laptop", amount)) == expected_approver


def test_unhandled_request_raises_at_the_end_of_the_chain() -> None:
    team_lead = TeamLead()
    team_lead.set_next(DepartmentHead())

    with pytest.raises(NotApprovedError):
        team_lead.approve(Purchase("server room", Decimal(50_000)))
