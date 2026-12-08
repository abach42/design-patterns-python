import pytest

from designpatterns.behavioral.observer.propertychange.calculate_duration_observer import (
    CalculateDurationObserver,
)
from designpatterns.behavioral.observer.propertychange.concrete_routing_subject import (
    ConcreteRoutingSubject,
)
from designpatterns.behavioral.observer.propertychange.geometry import Point
from designpatterns.behavioral.observer.propertychange.property_change_event import (
    PropertyChangeEvent,
)
from designpatterns.behavioral.observer.propertychange.route_entity import RouteEntity
from designpatterns.behavioral.observer.propertychange.route_log_observer import (
    RouteLogObserver,
)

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


def test_detached_observer_is_not_notified() -> None:
    subject = ConcreteRoutingSubject()
    duration = CalculateDurationObserver()
    subject.attach_observer(duration)
    subject.detach_observer(duration)

    subject.state_entity = ROUTE

    assert duration.duration_h is None


def test_detaching_an_unknown_observer_is_a_no_op() -> None:
    subject = ConcreteRoutingSubject()

    subject.detach_observer(RouteLogObserver())


def test_observer_ignores_other_properties() -> None:
    subject = ConcreteRoutingSubject()
    log = RouteLogObserver()

    log.property_change(PropertyChangeEvent(subject, "other_property", None, ROUTE))

    assert log.messages == ()
