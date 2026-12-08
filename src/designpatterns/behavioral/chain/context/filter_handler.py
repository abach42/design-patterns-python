from ..member import Member
from .abstract_handler import AbstractHandler


class FilterHandler(AbstractHandler):
    def __init__(self, members: list[Member], min_age: int = 40) -> None:
        super().__init__(members)
        self.min_age = min_age

    def handle(self) -> None:
        # the members are the shared context: filter in place, so the next handler sees it
        self._members[:] = [member for member in self._members if member.age >= self.min_age]

        self.handle_next()
