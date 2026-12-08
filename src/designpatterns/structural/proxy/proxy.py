from collections.abc import Callable

from .real_subject import RealSubject
from .subject import Subject


class Proxy(Subject):
    """Virtual proxy: creates the expensive real subject only on first access."""

    def __init__(self, create_subject: Callable[[], Subject] = RealSubject) -> None:
        self._create_subject = create_subject
        self._real_subject: Subject | None = None

    def fetch_data(self) -> str:
        if self._real_subject is None:
            self._real_subject = self._create_subject()
        return self._real_subject.fetch_data()
