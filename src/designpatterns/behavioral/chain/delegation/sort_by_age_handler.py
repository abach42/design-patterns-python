from .handler import Handler
from .member import Member


class SortByAgeHandler(Handler):
    def handle(self, members: list[Member]) -> list[Member]:
        return sorted(members, key=lambda member: member.age)
