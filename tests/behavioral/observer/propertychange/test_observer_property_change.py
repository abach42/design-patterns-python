import pytest

from designpatterns.behavioral.observer.propertychange.calculate_distance_observer import (
    CalculateDistanceObserver,
)
from designpatterns.behavioral.observer.propertychange.calculate_duration_observer import (
    CalculateDurationObserver,
)
from designpatterns.behavioral.observer.propertychange.concrete_routing_subject import (
    ConcreteRoutingSubject,
)
from designpatterns.behavioral.observer.propertychange.property_change_event import (
    PropertyChangeEvent,
)
from designpatterns.behavioral.observer.propertychange.route_entity import RouteEntity
from designpatterns.geometry import Point


def test_observers_listen_and_change_routing_information() -> None:
    subject = ConcreteRoutingSubject()
    CalculateDistanceObserver(subject)
    CalculateDurationObserver(subject)

    route = RouteEntity("way home", Point(0, 0), Point(20, 20))
    subject.set_state_entity(route)

    assert route.distance == pytest.approx(28.284271)
    assert route.duration == pytest.approx(5.656854)


def test_observer_order_does_not_matter() -> None:
    subject = ConcreteRoutingSubject()
    CalculateDurationObserver(subject)
    CalculateDistanceObserver(subject)

    route = RouteEntity("way home", Point(0, 0), Point(20, 20))
    subject.set_state_entity(route)

    assert route.distance == pytest.approx(28.284271)
    assert route.duration == pytest.approx(5.656854)


def test_detached_observer_is_not_notified() -> None:
    subject = ConcreteRoutingSubject()
    CalculateDistanceObserver(subject)
    duration_observer = CalculateDurationObserver(subject)
    subject.detach_observer(duration_observer)

    route = RouteEntity("way home", Point(0, 0), Point(20, 20))
    subject.set_state_entity(route)

    assert route.distance == pytest.approx(28.284271)
    assert route.duration == 0.0


def test_observer_ignores_other_properties() -> None:
    subject = ConcreteRoutingSubject()
    observer = CalculateDistanceObserver(subject)

    route = RouteEntity("way home", Point(0, 0), Point(20, 20))
    observer.property_change(PropertyChangeEvent(subject, "other_property", None, route))

    assert route.distance == 0.0
