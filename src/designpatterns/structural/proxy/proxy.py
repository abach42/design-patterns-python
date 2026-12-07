from .real_subject import RealSubject
from .subject import Subject


class Proxy(Subject):
    """Virtual proxy: creates the expensive RealSubject only on first access."""

    def __init__(self) -> None:
        self._real_subject: RealSubject | None = None

    def get_data(self) -> str:
        if self._real_subject is None:
            self._real_subject = RealSubject()
        return self._real_subject.get_data()

    @property
    def is_initialized(self) -> bool:
        return self._real_subject is not None
