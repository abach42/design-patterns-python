from typing import Protocol


class FileSystemComponent(Protocol):
    """Common interface of leaves and composites: clients treat both uniformly."""

    def get_size(self) -> int: ...

    def show_details(self) -> str: ...
