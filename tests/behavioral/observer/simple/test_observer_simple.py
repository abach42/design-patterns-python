import pytest

from designpatterns.behavioral.observer.simple.calculate_duration_observer import (
    CalculateDurationObserver,
)
from designpatterns.behavioral.observer.simple.concrete_routing_subject import (
    ConcreteRoutingSubject,
)
from designpatterns.behavioral.observer.simple.geometry import Point
from designpatterns.behavioral.observer.simple.route_entity import RouteEntity
from designpatterns.behavioral.observer.simple.route_log_observer import RouteLogObserver

ROUTE = RouteEntity("way home", Point(0, 0), Point(20, 20))


def test_attached_observers_react_to_a_new_route() -> None:
    subject = ConcreteRoutingSubject()
    log = RouteLogObserver()
    duration = CalculateDurationObserver()
    subject.attach_observer(log)
    subject.attach_observer(duration)

    subject.state_entity = ROUTE

    assert log.messages == ("way home: 28.28 km",)
    assert duration.duration_h == pytest.approx(5.656854)


def test_every_change_is_notified() -> None:
    subject = ConcreteRoutingSubject()
    log = RouteLogObserver()
    subject.attach_observer(log)

    subject.state_entity = ROUTE
    subject.state_entity = RouteEntity("to work", Point(0, 0), Point(3, 4))

    assert log.messages == ("way home: 28.28 km", "to work: 5.00 km")


def test_detached_observer_is_not_notified() -> None:
    subject = ConcreteRoutingSubject()
    duration = CalculateDurationObserver()
    subject.attach_observer(duration)
    subject.detach_observer(duration)

    subject.state_entity = ROUTE

    assert duration.duration_h is None
