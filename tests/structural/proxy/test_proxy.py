from designpatterns.structural.proxy.proxy import Proxy
from designpatterns.structural.proxy.real_subject import RealSubject
from designpatterns.structural.proxy.subject import Subject


class CountingFactory:
    def __init__(self) -> None:
        self.created = 0

    def __call__(self) -> Subject:
        self.created += 1
        return RealSubject()


def test_proxy_creates_the_real_subject_on_first_access_only() -> None:
    factory = CountingFactory()
    proxy = Proxy(factory)
    assert factory.created == 0

    proxy.fetch_data()
    proxy.fetch_data()

    assert factory.created == 1


def test_proxy_can_replace_the_real_subject() -> None:
    subject: Subject = Proxy()

    assert subject.fetch_data() == "real data"
