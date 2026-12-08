from designpatterns.creational.factorymethod.circle_creator import CircleCreator
from designpatterns.creational.factorymethod.geometry import Ellipse, Point, Rectangle
from designpatterns.creational.factorymethod.square_creator import SquareCreator


def test_circle_creator_creates_a_circle() -> None:
    shape = CircleCreator().create_product(Point(1, 1)).shape

    assert isinstance(shape, Ellipse)
    assert shape.width == 2 * CircleCreator.RADIUS


def test_square_creator_creates_a_square() -> None:
    shape = SquareCreator().create_product(Point(1, 1)).shape

    assert isinstance(shape, Rectangle)
    assert shape.width == SquareCreator.SIDE


def test_creator_logic_works_with_the_product_of_the_subclass() -> None:
    circles = CircleCreator().draw_row(Point(0, 0), count=3, spacing=100)
    squares = SquareCreator().draw_row(Point(0, 0), count=3, spacing=100)

    assert all(isinstance(shape, Ellipse) for shape in circles)
    assert all(isinstance(shape, Rectangle) for shape in squares)
    assert [square.x for square in squares] == [0, 100, 200]
