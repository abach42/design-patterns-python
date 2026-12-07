from ..member import Member
from .handler import Handler


class SortByAgeHandler(Handler):
    def handle(self, members: list[Member]) -> list[Member]:
        return sorted(members, key=lambda member: member.age)
