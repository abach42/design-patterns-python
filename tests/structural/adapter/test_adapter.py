import io
import json
from collections.abc import Iterator

import pytest

from designpatterns.structural.adapter.api_adapter import ApiAdapter
from designpatterns.structural.adapter.stream_adapter import StreamAdapter
from designpatterns.structural.adapter.target import Record, Target


def fetch_from_api() -> str:
    return '{"id": 42, "name": "John Doe"}'


def read_stream() -> Iterator[str]:
    return iter(["42,John Doe"])


def test_api_adapter() -> None:
    target: Target[Record] = ApiAdapter(fetch_from_api)

    assert target.fetch_data() == Record(42, "John Doe")


def test_api_adapter_raises_on_malformed_json() -> None:
    target: Target[Record] = ApiAdapter(lambda: "not json")

    with pytest.raises(json.JSONDecodeError):
        target.fetch_data()


def test_stream_adapter() -> None:
    target: Target[Record] = StreamAdapter(read_stream)

    assert target.fetch_data() == Record(42, "John Doe")


def test_stream_adapter_reads_a_text_stream_with_line_endings() -> None:
    target: Target[Record] = StreamAdapter(lambda: io.StringIO("42,John Doe\n43,Jane Doe\n"))

    assert target.fetch_data() == Record(42, "John Doe")


def test_stream_adapter_raises_on_a_line_without_separator() -> None:
    target: Target[Record] = StreamAdapter(lambda: iter(["42"]))

    with pytest.raises(ValueError, match="Expected 'id,name'"):
        target.fetch_data()


def test_stream_adapter_raises_on_empty_stream() -> None:
    target: Target[Record] = StreamAdapter(lambda: iter([]))

    with pytest.raises(ValueError, match="The stream is empty"):
        target.fetch_data()
