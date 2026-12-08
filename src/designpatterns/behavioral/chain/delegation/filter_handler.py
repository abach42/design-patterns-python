from .handler import Handler
from .member import Member


class FilterHandler(Handler):
    def __init__(self, min_age: int = 40) -> None:
        self.min_age = min_age

    def handle(self, members: list[Member]) -> list[Member]:
        return [member for member in members if member.age >= self.min_age]
