from .file_system_component import FileSystemComponent


class File(FileSystemComponent):
    """Leaf: has no children; its size is stored, not computed."""

    def __init__(self, name: str, size: int) -> None:
        self.name = name
        self._size = size

    @property
    def size(self) -> int:
        return self._size

    def show_details(self) -> str:
        return f"File: {self.name} ({self.size} KB)"
