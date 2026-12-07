import pytest

from designpatterns.behavioral.interpreter.and_expression import AndExpression
from designpatterns.behavioral.interpreter.context import Context, UndefinedVariableError
from designpatterns.behavioral.interpreter.not_expression import NotExpression
from designpatterns.behavioral.interpreter.or_expression import OrExpression
from designpatterns.behavioral.interpreter.variable_expression import VariableExpression


def test_expression_tree_with_not() -> None:
    context = Context({"a": True, "b": False, "c": True})

    expression = AndExpression(
        VariableExpression("a"),
        NotExpression(
            OrExpression(
                VariableExpression("b"),
                VariableExpression("c"),
            )
        ),
    )

    assert expression.interpret(context) is False


def test_only_not_expression() -> None:
    context = Context({"a": False})

    expression = NotExpression(VariableExpression("a"))

    assert expression.interpret(context) is True


def test_or_is_true_if_one_side_is_true() -> None:
    context = Context({"a": False, "b": True})

    expression = OrExpression(VariableExpression("a"), VariableExpression("b"))

    assert expression.interpret(context) is True


def test_unknown_variable_raises() -> None:
    context = Context({"a": True})

    expression = AndExpression(VariableExpression("a"), VariableExpression("typo"))

    with pytest.raises(UndefinedVariableError, match="typo"):
        expression.interpret(context)
