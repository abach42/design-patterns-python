from designpatterns.structural.proxy.proxy import Proxy
from designpatterns.structural.proxy.subject import Subject


def test_proxy_creates_real_subject_lazily() -> None:
    proxy = Proxy()

    assert not proxy.is_initialized

    result = proxy.get_data()

    assert result == "real data"
    assert proxy.is_initialized


def test_proxy_can_replace_the_real_subject() -> None:
    subject: Subject = Proxy()

    assert subject.get_data() == "real data"
