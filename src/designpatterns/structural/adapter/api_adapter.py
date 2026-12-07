import json

from .api_adaptee import ApiAdaptee
from .target import Record, Target


class ApiAdapter(Target[Record]):
    """Translates the JSON string of the API into a Record.

    Malformed input raises (json.JSONDecodeError, KeyError) instead of being hidden
    behind an empty record: the caller decides how to handle it.
    """

    def __init__(self, api_adaptee: ApiAdaptee[str]) -> None:
        self._api_adaptee = api_adaptee

    def fetch_data(self) -> Record:
        json_object = json.loads(self._api_adaptee())
        return Record(int(json_object["id"]), str(json_object["name"]))
