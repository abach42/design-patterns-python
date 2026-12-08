from .subject import Subject


class RealSubject(Subject):
    """Stands for an object that is expensive to create, e.g. it opens a connection."""

    def fetch_data(self) -> str:
        return "real data"
