import pytest

from designpatterns.structural.bridge.circle_shape import CircleShape
from designpatterns.structural.bridge.geometry import (
    Circle3D,
    Ellipse,
    Point,
    Rectangle,
    Rectangle3D,
)
from designpatterns.structural.bridge.rectangle_shape import RectangleShape
from designpatterns.structural.bridge.renderer_2d import Renderer2D
from designpatterns.structural.bridge.renderer_3d import Renderer3D


def test_circle_with_2d_renderer() -> None:
    circle = CircleShape(Renderer2D(), 5.0, Point(10, 10))

    # the top-left corner of the bounding box is shifted by the radius
    assert circle.draw() == Ellipse(5, 5, 10, 10)


def test_rectangle_with_2d_renderer() -> None:
    rectangle = RectangleShape(Renderer2D(), 10.0, 5.0, Point(1, 2))

    assert rectangle.draw() == Rectangle(1, 2, 10, 5)


def test_rectangle_with_3d_renderer() -> None:
    rectangle = RectangleShape(Renderer3D(), 10.0, 5.0, Point(0, 0))

    result = rectangle.draw()

    assert isinstance(result, Rectangle3D)
    assert (result.width, result.height) == (10.0, 5.0)
    assert result.top_left.z == 0.0  # the 3D renderer puts 2D shapes on z = 0


def test_circle_with_3d_renderer() -> None:
    circle = CircleShape(Renderer3D(), 7.5, Point(5, 5))

    result = circle.draw()

    assert isinstance(result, Circle3D)
    assert result.radius == pytest.approx(7.5)
    assert result.center.z == 0.0  # the 3D renderer puts 2D shapes on z = 0
