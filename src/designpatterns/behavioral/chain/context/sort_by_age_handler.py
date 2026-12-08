from .abstract_handler import AbstractHandler


class SortByAgeHandler(AbstractHandler):
    def handle(self) -> None:
        self._members.sort(key=lambda member: member.age)

        self.handle_next()
