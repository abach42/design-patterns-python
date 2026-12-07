from designpatterns.creational.prototype.circle_prototype import CirclePrototype
from designpatterns.creational.prototype.square_prototype import SquarePrototype


def test_circle_should_be_not_same_but_equal() -> None:
    circle_prototype = CirclePrototype(x=1, y=1, color="blue", radius=10)

    circle = circle_prototype.clone()

    assert circle is not circle_prototype
    assert circle == circle_prototype


def test_square_should_be_not_same_but_equal() -> None:
    square_prototype = SquarePrototype(x=1, y=1, color="yellow", side=10)

    square = square_prototype.clone()

    assert square is not square_prototype
    assert square == square_prototype


def test_clone_is_independent_of_its_prototype() -> None:
    circle_prototype = CirclePrototype(x=1, y=1, color="blue", radius=10)

    circle = circle_prototype.clone()
    circle.color = "red"

    assert circle_prototype.color == "blue"
