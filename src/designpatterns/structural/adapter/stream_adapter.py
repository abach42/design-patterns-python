from collections.abc import Iterable

from .stream_adaptee import StreamAdaptee
from .target import Record, Target


class StreamAdapter(Target[Record]):
    """Translates the first CSV line ("id,name") of the stream into a Record."""

    def __init__(self, stream_adaptee: StreamAdaptee[Iterable[str]]) -> None:
        self._stream_adaptee = stream_adaptee

    def fetch_data(self) -> Record:
        first_line = next(iter(self._stream_adaptee()), None)
        if first_line is None:
            raise ValueError("The stream is empty")

        # lines read from a text stream keep their line ending
        record_id, separator, name = first_line.rstrip("\r\n").partition(",")
        if not separator:
            raise ValueError(f"Expected 'id,name', got {first_line!r}")
        return Record(int(record_id), name)
